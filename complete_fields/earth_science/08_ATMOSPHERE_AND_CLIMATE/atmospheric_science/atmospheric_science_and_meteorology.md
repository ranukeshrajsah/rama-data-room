---
title: Atmospheric Science and Meteorology
corpus_id: earth_science
corpus_path: complete_fields/earth_science/08_ATMOSPHERE_AND_CLIMATE/atmospheric_science/atmospheric_science_and_meteorology.md
document_type: document
last_reviewed: 2026-11-24
---
# Atmospheric Science and Meteorology

```yaml
id: 08_ATMOSPHERE_AND_CLIMATE/atmospheric_science/atmospheric_science_and_meteorology
title: Atmospheric Science and Meteorology
department: 08_ATMOSPHERE_AND_CLIMATE
subject: atmospheric_science
authoring_agent: AG-12
date: 2026-11-24
word_count: 5005
status: draft
units: SI (noted conversions where relevant)
```






## 1. Introduction

Atmospheric science — meteorology in its broadest sense — is the study of the gaseous envelope that surrounds Earth: its composition, its thermodynamic and dynamic behavior, its interaction with the solid planet, the ocean, the cryosphere, and the biosphere, and the observable phenomena (weather, climate) that emerge from those interactions. The field draws on fluid dynamics, thermodynamics, radiative transfer, cloud microphysics, and statistical forecasting, and it has matured from an empirical craft into a quantitative predictive science powered by satellites, surface networks, aircraft, radar, and numerical simulation.

This treatise covers the physical foundations of the atmosphere: its vertical structure and composition; thermodynamics, stability, and energy; pressure fields and the equations of motion; the general circulation; synoptic-scale and mesoscale weather systems; tropical cyclones and tornadoes; the monsoon system; cloud microphysics and precipitation; atmospheric electricity; air pollution meteorology; numerical weather prediction; and severe-weather climatology. The companion treatises address climate science proper and paleoclimate reconstruction; the three share much of the same physics but differ in timescale and in methods of inference.

## 2. Composition and Vertical Structure

### 2.1 Bulk composition

The atmosphere is a mechanical mixture of gases held by gravity, with mean molecular weight approximately 28.97 g mol⁻¹. To well below the homopause (~100 km), turbulent mixing keeps the proportions of the well-mixed gases essentially constant with height:

- **Nitrogen (N₂):** ~78.08% by volume — inert, non-greenhouse, the bulk diluent of the atmosphere.
- **Oxygen (O₂):** ~20.95% — oxidant; its photochemical fate produces ozone.
- **Argon (Ar):** ~0.934% — chemically inert noble gas.
- **Carbon dioxide (CO₂):** ~421 ppm (2024, Mauna Loa) and rising — well-mixed on decadal timescales, radiatively active.
- **Other trace gases:** neon, helium, methane (CH₄ ~1.9 ppm), nitrous oxide (N₂O ~335 ppb), ozone (O₃, highly variable), and hundreds of anthropogenic or biogenic species.
- **Water vapor (H₂O):** 0–4% by volume; NOT well mixed — concentrated in the troposphere, with an e-folding scale of roughly 2–3 km.

### 2.2 The hydrostatic principle

Because the atmosphere is in approximate hydrostatic balance (vertical pressure-gradient force balanced by gravity), pressure decreases exponentially with height. For an isothermal atmosphere of temperature T with mean molecular weight M, the barometric formula gives

  p(z) = p₀ exp(−Mgz / RT)

with scale height H = RT/(Mg) ≈ 8.4 km for T ≈ 255 K. Real atmospheres are not isothermal, and the exact relation is given by the hypsometric equation (§4).

### 2.3 Vertical thermal structure

Atmospheric temperature generally decreases with height in the troposphere, increases in the stratosphere, decreases through the mesosphere, and increases again in the thermosphere:

| Layer | Altitude range | Typical lapse rate | Dominant physics |
|---|---|---|---|
| Troposphere | surface–~12 km (tropopause) | −6.5 K km⁻¹ average | convection, weather, water vapor |
| Stratosphere | tropopause–~50 km (stratopause) | ~+1 to +2 K km⁻¹ | ozone absorption, stable stratification |
| Mesosphere | stratopause–~85 km (mesopause) | strongly negative | radiative cooling, noctilucent clouds |
| Thermosphere | mesopause–~600 km+ | very hot (>1000 K) | extreme UV/EUV absorption, negligible density |

The **tropopause** (lowest at ~8 km at the poles, ~17 km in the tropics) marks the boundary between the turbulent, convective troposphere and the stably stratified stratosphere. The tropopause itself is defined by the level where the lapse rate falls below −2 K km⁻¹ (WMO criteria); secondary and polar tropopauses complicate this picture. Above ~100 km molecular diffusion replaces turbulent mixing (homopause), and species segregate by molecular mass.

The **ozone layer** (~15–35 km) absorbs UV-B and UV-C via the Chapman cycle: O₂ photolysis produces O atoms, O + O₂ + M → O₃ + M, and O₃ photolyzes back to O + O₂; catalytic cycles involving NO, HOₓ, and ClO destroy ozone. Stratospheric ozone depletion by anthropogenic halocarbons (Montreal Protocol response) is the canonical success story of atmospheric science.

### 2.4 Other constituents

Aerosols — solid and liquid particles from dust, sea salt, sulfate, biomass burning, and industrial sources — control cloud nucleation and radiative transfer. Their vertical distribution is concentrated in the boundary layer (0–~1–2 km) but extends globally via long-range transport.

## 3. Atmospheric Thermodynamics

### 3.1 The first law and potential temperature

For an ideal-gas parcel undergoing adiabatic changes, the first law of thermodynamics combined with the ideal gas law yields

  cₚ dT − α dp = 0,   α = 1/ρ = RT/(pM)

where cₚ ≈ 1004 J kg⁻¹ K⁻¹ is the specific heat at constant pressure. Integrating gives the **Poisson relation**:

  T p^(−R/cₚ) = const   ⟹   T₂/T₁ = (p₂/p₁)^(R/cₚ) = (p₂/p₁)^κ,  κ = R/cₚ ≈ 0.286

Because pressure decreases with height, an ascending parcel expands and cools; a descending parcel compresses and warms. The rate of temperature change with height in an adiabatic process defines the **dry adiabatic lapse rate**:

  Γ_d = g/cₚ ≈ 9.8 K km⁻¹

### 3.2 Moist processes and the wet adiabatic lapse rate

When water vapor condenses, latent heat (Lᵥ ≈ 2.5×10⁶ J kg⁻¹ at 0 °C) is released, reducing the effective cooling rate. The **moist adiabatic lapse rate** Γₘ is typically 4–7 K km⁻¹, smaller in magnitude than Γ_d, and depends on temperature and pressure through the Clausius–Clapeyron relation:

  dP*/dT = Lᵥ P* / (Rᵥ T²)

giving saturation vapor pressure P*(T) (the Tetens/Bolton forms are standard approximations). An approximate expression for the moist adiabatic lapse rate, derived by combining the first law with conservation of equivalent potential temperature, is

  Γₘ ≈ Γ_d · [1 + Lᵥ rₛ / (R_d T)] / [1 + Lᵥ² rₛ ε / (cₚ R_d T²)]

where rₛ is the saturation mixing ratio. Moist adiabatic ascent is the engine of all moist convection.

### 3.3 Potential temperature and stability

**Potential temperature** θ is the temperature a parcel would have if brought adiabatically to 1000 hPa:

  θ = T (p₀/p)^κ,   p₀ = 1000 hPa

In a well-mixed dry boundary layer θ is nearly constant with height; in the free troposphere θ generally increases with height. The environmental lapse rate Γ_env = −dT/dz determines stability:

- **Unstable** (Γ_env > Γ_d): displaced parcels accelerate away — free convection.
- **Conditionally unstable** (Γₘ < Γ_env < Γ_d): parcels are stable while dry but unstable once saturated — the typical state of the lower/mid troposphere; convection requires lifting to the **level of free convection (LFC)** and is limited by the **equilibrium level (EL)**.
- **Stable** (Γ_env < Γₘ): all displacements damped.
- **Absolutely unstable**: rare; requires Γ_env > Γ_d throughout.

The relevant parcel variable for moist convection is **equivalent potential temperature** θₑ (or moist static energy h = cₚT + gz + Lᵥq). Conditional instability is assessed by comparing the parcel's θₑ (lifted moist adiabatically) with the environmental θₑ profile.

### 3.4 Convective available potential energy (CAPE)

CAPE quantifies the maximum kinetic energy obtainable from a lifted parcel:

  CAPE = ∫_{LFC}^{EL} g (T_v,parcel − T_v,env)/T_v,env dz

expressed in J kg⁻¹ (equivalently m² s⁻²), typically computed from the positive area between the parcel and environment on a skew-T/log-p diagram. Typical values: 0–1000 J kg⁻¹ weak, 1000–2500 moderate, >2500–4000 strong, >4000 extreme (severe-storm territory). CAPE measures instability but not organization; the combination of CAPE with vertical wind shear determines severe-storm potential. The **Bulk Richardson number** R_B = CAPE / (½ ΔV²) is used to estimate convective updraft speed: w_max ≈ √(2·CAPE) and entrainment reduces this; parcels typically reach 50–90% of the theoretical maximum.

### 3.5 Other thermodynamic indices

- **Lifting condensation level (LCL):** height where a lifted parcel saturates; approximated by T − T_d over ~8 °C km⁻¹ (or the Bolton formula using θ and mixing ratio).
- **K-index, Showalter index, lifted index:** empirical stability indices combining temperature and dewpoint at multiple levels.
- **Wet-bulb temperature** T_w: lowest temperature achievable by evaporative cooling at constant enthalpy; the limit for human survivability and the basis of heat-stress metrics (WBGT adds wind and radiation).
- **Virtual temperature** T_v = T(1 + 0.61qᵥ − qₗ): accounts for moisture buoyancy; essential in tropical boundary layers where qᵥ ~ 20 g kg⁻¹ makes T_v exceed T by ~1 K.

## 4. Pressure, Height, and the Hypsometric Equation

Pressure is the weight of the overlying air per unit area:

  p = ∫₀^∞ ρ g dz

The **hypsometric equation** relates thickness of a pressure layer to the mean virtual temperature:

  Z₂ − Z₁ = (R_d T̄_v / g) ln(p₁/p₂)

with R_d = 287 J kg⁻¹ K⁻¹ the gas constant for dry air and g ≈ 9.80665 m s⁻². For the full 1000–500 hPa layer, thickness ≈ 5.8 km at mean T_v = 255 K; each 1 K warming increases the 1000–500 hPa thickness by ~40 m. This is why warm air aloft is associated with high heights on pressure surfaces — the foundation of **height/thickness anomaly** forecasting: 500 hPa height anomalies are the primary dynamical variable of midlatitude weather prediction, and their evolution is governed by the quasigeostrophic vorticity equation.

**Geopotential height** Z = Φ/g uses Φ = ∫g dz so that pressure surfaces map cleanly onto a nearly uniform gravitational field.

## 5. Atmospheric Dynamics

### 5.1 The equations of motion

The horizontal momentum equations in a rotating frame include pressure-gradient force, Coriolis acceleration, friction, and metric terms:

  du/dt − fv = −(1/ρ)∂p/∂x − (drag) + curvature terms
  dv/dt + fu = −(1/ρ)∂p/∂y − (drag)

with Coriolis parameter f = 2Ω sin φ (Ω = 7.292×10⁻⁵ s⁻¹). The scale analysis — Rossby number Ro = U/(fL) ≪ 1 for synoptic scales — yields the dominant balances.

### 5.2 Coriolis effect

The Coriolis force deflects moving air to the right in the Northern Hemisphere (left in the Southern), with magnitude proportional to f and wind speed. It vanishes at the equator, which is why tropical cyclones require at least ~5° latitude and why equatorial airflow is dominated by pressure gradients and friction rather than geostrophic balance.

### 5.3 Geostrophic and gradient wind

Where the pressure-gradient force and Coriolis force balance (friction negligible, Ro ≪ 1),

  **Geostrophic wind:**  u_g = −(1/ρf) ∂p/∂y,  v_g = (1/ρf) ∂p/∂x
  equivalently V_g = (1/fρ)|∇p|, directed parallel to isobars with low pressure to the left (NH).

The corresponding **geopotential height** form, V_g = (g/f)|∇Z|, is the working equation of operational forecasting. Around a low, geostrophic flow is cyclonic (counterclockwise in NH); around a high, anticyclonic.

In curved flow, centrifugal acceleration matters; the **gradient wind** is

  V²/r + fV = (1/ρ)|∇p|

which is cyclostrophically enhanced around tight lows and reduced around highs. For synoptic scales V_g is typically 70–95% of the actual wind; the ageostrophic component (directed across isobars) drives convergence/divergence, vertical motion, and weather.

### 5.4 Friction and the Ekman layer

In the planetary boundary layer (~0–1 km), friction rotates wind toward low pressure, producing cross-isobar flow toward lows and away from highs. The theoretical Ekman spiral applies to a neutral, barotropic boundary layer; real boundary layers are stratified and non-neutral, but the qualitative result stands: friction-driven convergence into lows forces ascent; divergence out of highs forces subsidence. This frictionally induced secondary circulation is the engine of synoptic-scale vertical motion.

## 6. The General Circulation

### 6.1 Radiative-convective framework

The atmosphere-ocean system redistributes heat from the equatorial surplus (~net absorption at low latitudes) to polar deficits. The poleward transport is carried by a combination of atmospheric circulation, ocean circulation, and latent heat flux; roughly 2/3 is atmospheric. The Hadley cell transports about half the tropical heat; midlatitude eddies carry the rest.

### 6.2 The three-cell model

- **Hadley cell** (0°–~30°): thermally direct. Air rises near the equator (ITCZ), flows poleward aloft, sinks in the subtropics (~30°), returns equatorward at the surface (the trade winds). Thermally direct cells convert available potential energy to kinetic energy.
- **Ferrel cell** (~30°–60°): thermally indirect, eddy-driven. Midlatitude baroclinic eddies transport heat poleward, driving surface westerlies poleward aloft... — actually the Ferrel cell has poleward flow near the surface in the midlatitudes and equatorward flow aloft, driven by eddy momentum fluxes rather than heating.
- **Polar cell** (60°–90°): thermally direct; cold dense air sinks at the pole, flows equatorward, rises near 60°, returns aloft. Polar easterlies at the surface.

The boundaries between cells shift seasonally, producing the seasonal migration of the ITCZ and monsoons.

### 6.3 Jet streams and Rossby waves

The **subtropical jet** (~30°, 200–300 hPa, ~30–50 m s⁻¹) bounds the Hadley cell; the **polar front jet** (~50–60°) sits over the polar front; the **low-level jet** (~30°, 850 hPa) drives moisture transport in monsoon regions.

Jet streams are waveguides for **Rossby waves** — large-scale meanders of the polar front jet on scales of thousands of kilometers, propagating westward relative to the flow (Rossby wave speed c ≈ U − βL²/4π²). Rossby waves arise from the meridional gradient of the Coriolis parameter (β = 2Ωcosφ/a) acting on displaced air parcels: conservation of absolute vorticity f + ζ requires that poleward-displaced parcels develop anticyclonic relative vorticity. The quasi-geostrophic vorticity equation,

  (∂/∂t + V_g·∇)(ζ_g + f) = f₀ ∂ω/∂p,

governs the evolution of these waves and underlies most synoptic dynamics. Rossby wave breaking — the irreversible deformation of waves into filaments — drives the midlatitude eddy heat transport and produces blocking highs and cutoff lows.

### 6.4 The Walker circulation and ENSO

In the tropics, zonal overturning (the Walker circulation) couples the ocean and atmosphere: warm pool convection over the western Pacific drives rising motion, upper-level return flow, subsidence over the cooler eastern Pacific, and surface trade winds. El Niño–Southern Oscillation (ENSO) is the dominant mode of interannual variability in this coupled system, with global teleconnections reaching the midlatitudes.

## 7. Synoptic-Scale Weather Systems

### 7.1 Fronts

Fronts are boundaries between air masses with strong horizontal temperature gradients. Four types:

- **Cold front:** cold air advancing beneath warm air, steep slope (~1:50–1:100); narrow band of showers and thunderstorms; passage marked by wind shift, temperature drop, pressure minimum then rise.
- **Warm front:** warm air overrunning cold air, gentle slope (~1:200); broad stratiform precipitation ahead; gradual warm-sector arrival.
- **Occluded front:** cold front catches warm front; warm air lifted aloft; complex precipitation.
- **Stationary front:** little movement; persistent convergence and precipitation bands.

Fronts are zones of strong horizontal temperature gradient; the thermal wind relation — V_g changes with height in proportion to the horizontal temperature gradient — means fronts tilt with height and support vertical motion via isentropic upglide.

### 7.2 Extratropical cyclones

Midlatitude cyclones (lows) form along the polar front through **baroclinic instability**: horizontal temperature contrasts provide potential energy; slantwise convection converts it to kinetic energy. The Norwegian cyclone model describes the lifecycle: (1) incipient wave on the polar front; (2) frontal fracture into warm and cold fronts; (3) occlusion; (4) decay. Mature cyclones have warm, cold, and occluded fronts and a central pressure typically 980–1000 hPa, extreme cases below 950 hPa (bomb cyclones deepen ≥24 hPa in 24 hPa... ≥24 hPa/24 hPa definition: ≥24 hPa in 24 hours).

Cyclones are not symmetric: the comma cloud, dry slot (stratospheric intrusion), and bent-back front are characteristic structures visible in satellite imagery.

### 7.3 Anticyclones

Highs are associated with descending air, divergence aloft, clear skies, and stable conditions. Subtropical highs anchor the descending branches of Hadley cells; blocking highs can stall weather patterns for weeks. Anticyclones are less violent than lows but dominate drought and heatwave persistence.

### 7.4 Air masses and the polar front

Air masses (continental polar, maritime polar, continental tropical, maritime tropical, etc.) are classified by source region temperature and moisture. The polar front separates polar from tropical air masses and is the breeding ground for cyclones.

## 8. Mesoscale Systems

### 8.1 Thunderstorms and their morphology

Ordinary (air-mass) thunderstorms progress through cumulus, mature, and dissipating stages over ~30–60 minutes. The mature stage has a strong updraft, downdraft, precipitation core, and an anvil. Three-dimensional radar reflectivity reveals cores, hooks, and inflow notches.

### 8.2 Supercells

The most severe thunderstorms are **supercells**: persistent rotating updrafts sustained by strong vertical wind shear (typically >20 m s⁻¹ over 0–6 km) via the **tilting and stretching** of horizontal vorticity. The updraft rotates about a vertical axis (mesocyclone), producing a wall cloud and often a tornado. Supercells last hours and produce the largest hail, strongest winds, and most violent tornadoes. Key ingredients: CAPE, deep-layer shear, storm-relative helicity (SRH), and a veering wind profile.

### 8.3 Squall lines, bow echoes, and derechos

Linear convective systems produce **squall lines** with gust fronts and heavy rain. **Bow echoes** are radar signatures of strong rear-inflow jets that drive damaging straight-line winds; when winds exceed 26 m s⁻¹ (50 kt) for ≥400 km along a path, the event is a **derecho**. Mesoscale convective systems (MCSs) produce most warm-season heavy rainfall in many regions.

### 8.4 Downbursts and microbursts

Convective downdrafts accelerate in dry air entrainment (evaporative cooling), reaching >60 m s⁻¹ in extreme microbursts; they are a leading cause of aviation accidents and are detected by Doppler radar velocity couplets and surface mesonets.

## 9. Tropical Cyclones

### 9.1 Formation requirements

Tropical cyclones (hurricanes, typhoons, cyclones) require: (1) sea surface temperature >26–27 °C to sufficient depth (~50 m); (2) sufficient Coriolis (≥5° latitude); (3) weak vertical wind shear; (4) a pre-existing disturbance with low-level vorticity; (5) mid-level moisture. The primary energy source is latent heat release from condensation over warm ocean, with the ocean surface cooled by upwelling and reduced by eyewall passage.

### 9.2 Structure

A mature tropical cyclone has:

- **Eye:** 20–50 km diameter, clear, warm (~1–2 °C above surroundings aloft), weak pressure gradient, light winds.
- **Eyewall:** ring of intense convection with the strongest winds and heaviest rain; the radius of maximum wind (RMW) typically 20–50 km.
- **Rainbands:** spiral bands of convection spiraling inward.
- **Outflow:** anticyclonic upper-level outflow (the outflow jet) ventilating the core.
- **Warm core:** temperature anomaly up to 10–15 °C at the tropopause, making tropical cyclones warm-core low-pressure systems that decay over land or cool water.

### 9.3 Intensity scales and dynamics

The **Saffir–Simpson Hurricane Wind Scale** classifies Atlantic/NE Pacific hurricanes by maximum sustained wind:

| Category | Wind (kt) | Pressure (hPa, typical) | Damage |
|---|---|---|---|
| 1 | 64–82 | >980 | minimal |
| 2 | 83–95 | 965–980 | moderate |
| 3 | 96–112 | 945–965 | extensive |
| 4 | 113–136 | 920–945 | catastrophic |
| 5 | ≥137 | <920 | devastating |

The central pressure deficit relates to wind speed through gradient-wind balance: for gradient wind V at radius r,

  (1/ρ)(∂p/∂r) = V²/r + fV

integrated inward gives a pressure–wind relationship. Rapid intensification (≥30 kt in 24 h) occurs when eyewall convection and ocean heat content are favorable; eyewall replacement cycles cause fluctuations. Other scales: the **Japan Meteorological Agency** scale, **IMD** scale (India), and the **Beaufort scale**.

### 9.4 Track forecasting

Tropical cyclone motion is steered by the deep-layer mean flow plus beta drift (poleward-westward drift of ~1–2 m s⁻¹). The greatest forecast uncertainty is recurvature and landfall timing; ensemble prediction systems quantify this uncertainty.

## 10. Tornadoes

Tornadoes are violently rotating columns of air in contact with both cloud and ground, produced by strong vertical vorticity in supercells. Key processes:

- **Vortex stretching:** convergence in the boundary layer concentrates vertical vorticity; updraft stretching amplifies it (conservation of angular momentum: ω ∝ 1/A).
- **Wall cloud:** rotating lowering at the cloud base, often with a visible condensation funnel.
- **Rear-flank downdraft (RFD):** wraps around the mesocyclone, creating the occlusion-like structure associated with tornadogenesis.
- **Dissipation:** loss of inflow, occlusion by precipitation, or RFD surge.

Intensity is measured by the **Enhanced Fujita (EF) scale**, derived from damage surveys mapping the Enhanced Fujita scale to estimated 3-second gust speeds: EF0 <38 m s⁻¹ … EF5 >89 m s⁻¹ (≈200 mph). Most tornadoes are weak (EF0–EF1) and short-lived; violent EF4–EF5 tornadoes are rare but produce most fatalities. Tornado outbreaks cluster in "Dixie Alley" (Gulf Coast) and "Tornado Alley" (Great Plains), peaking in spring when instability (CAPE) and shear coexist.

## 11. Monsoons

Monsoons are seasonal reversals of wind and precipitation driven by differential heating of land and ocean:

- **South Asian monsoon:** the world's strongest. In summer, intense heating of the Tibetan Plateau and Indian subcontinent creates a thermal low; cross-equatorial flow carries moisture from the Indian Ocean, converging in the monsoon trough over northern India; the low-level jet transports moisture ~2000 km inland. The onset (June), active/break spells, and withdrawal (September–October) are governed by the interaction of the Somali jet, Tibetan heat source, and tropical waves. Breaks are associated with northward-shifted monsoon trough and midlatitude troughs.
- **Other monsoons:** West African (drives Sahel rainfall), Australian (boreal winter), North American (Arizona/Arizona–Mexico), East Asian (mei-yu/baiu front), and the Southeast Asian maritime monsoon.
- **Mechanisms:** thermal contrast, orographic uplift (Western Ghats, Himalayas), land-sea contrast, SST patterns, and upper-level anticyclone over the heated land. Monsoon failures (e.g., Sahel droughts of the 1970s–80s) link to SST teleconnections and land-use change.

## 12. Cloud Physics and Microphysics

### 12.1 Cloud formation

Clouds form when air cools to saturation. Rising air cools at the dry adiabatic rate until the LCL, then at the moist adiabatic rate. Cloud types are classified by altitude and morphology (WMO classification): high (cirrus, cirrocumulus, cirrostratus), middle (altocumulus, altostratus), low (stratus, stratocumulus, nimbostratus), and vertical (cumulus, cumulonimbus). Cloud base height ≈ LCL; thickness reflects buoyancy and stability.

### 12.2 Condensation nuclei and droplet growth

Droplets cannot form spontaneously; they nucleate on **cloud condensation nuclei** (CCN) — hygroscopic particles (sea salt, sulfate, dust) that lower the saturation vapor pressure over a curved solution droplet (Köhler theory). Köhler curves describe the equilibrium vapor pressure over a droplet as a function of radius; activation occurs when ambient supersaturation exceeds the critical supersaturation of the nucleus (~0.01–1%).

Condensation alone produces droplets of ~10–20 μm radius that fall at ~1 cm s⁻¹ — far too slow to reach the ground. Growth proceeds by:

- **Condensational growth:** vapor diffusion onto droplets; growth rate dr/dt ∝ (S − S_eq)/r.
- **Collisional coalescence:** collision–coalescence in warm clouds (droplet collision efficiency increases with size disparity; gravitational collection produces raindrops ~1–2 mm).
- **The Bergeron process** (ice-phase): at temperatures below freezing, saturation vapor pressure over ice is lower than over supercooled water; ice crystals grow at the expense of supercooled droplets. The Wegener–Bergeron–Findeisen mechanism is the dominant precipitation mechanism in midlatitude mixed-phase clouds.
- **Riming, aggregation (snowflake growth by crystal sticking), and accretion** complete the ice-phase pathways.

### 12.3 Precipitation types

Rain, snow, sleet, freezing rain (supercooled rain freezing on contact), graupel, and hail. Hail forms in strong updrafts (≥20–30 m s⁻¹) where supercooled droplets accrete and freeze in layers (visible as alternating clear/opaque shells in cross-section); largest hailstones exceed 10 cm and 500 g.

### 12.4 Cloud radiative effects

Clouds exert a net cooling (albedo effect exceeds greenhouse trapping for low clouds) but high cirrus warms. The competition between shortwave reflection and longwave trapping is quantified by cloud radiative forcing; cloud feedback remains the largest uncertainty in climate sensitivity (§climate_science).

## 13. Atmospheric Electricity

### 13.1 The global circuit

The atmosphere is a weakly conducting global circuit: ~1000–2000 A flows continuously between the ionosphere and Earth's surface, driven by thunderstorms acting as generators. Fair-weather current density is ~1–2 pA m⁻²; ionospheric potential ~250–300 kV.

### 13.2 Lightning physics

Lightning is a rapid electrical discharge in a cumulonimbus cloud. The discharge sequence: (1) stepped leader propagates downward in ~50 m steps; (2) return stroke — a fast (~10⁷ m s⁻¹) luminous channel carrying ~10–200 kA heats air to ~30,000 K, producing the thunderclap (shock wave from explosive expansion); (3) subsequent strokes via dart leaders. Total energy per flash ~10⁹ J.

- **Types:** cloud-to-ground (CG), intracloud (IC, most common), cloud-to-cloud, and sprites/jets/blue jets in the upper atmosphere.
- **Charge separation:** non-inductive charging (rebounding collisions between graupel and ice crystals in the presence of supercooled water) separates positive charge to the anvil and negative charge to mid-levels; positive charge concentrates near the cloud base and in the lower positive region.
- **Global lightning:** ~44 flashes per second (satellite LIS/OTD estimates); concentrated over land, tropical continents, and afternoon hours.

### 13.3 Other electrical phenomena

St. Elmo's fire (corona discharge on pointed conductors), ball lightning (disputed mechanism), volcanic lightning (ash charging), and electrophonic effects.

## 14. Air Pollution Meteorology

Air pollution dispersion is governed by boundary-layer meteorology:

- **The Gaussian plume model** describes steady-state dispersion from a point source: concentration at downwind distance x is

  χ(x,y,z) = Q/(2π u σ_y σ_z) · exp(−y²/2σ_y²) · [exp(−(z−H)²/2σ_z²) + exp(−(z+H)²/2σ_z²)]

  where Q is emission rate, u wind speed, H effective stack height, σ_y, σ_z dispersion coefficients (Pasquill–Gifford stability classes A–F).
- **Stability classes** (Pasquill–Gifford) determine plume spread: unstable (A–B) → wide meandering plume; neutral (D) → conical; stable (E–F) → narrow, high-concentration plume with fumigation at top.
- **Inversions** (temperature increasing with height) cap vertical mixing; surface inversions trap pollutants at night and in valleys, producing smog episodes. The **urban heat island** modifies local circulation.
- **Ventilation coefficient** = mixing depth × wind speed, a measure of pollution removal capacity.
- **Photochemical smog:** NOₓ + VOCs + sunlight → O₃, PAN, secondary aerosols; the Los Angeles smog paradigm. Stratospheric ozone vs. tropospheric ozone distinction is critical.
- **Acid deposition:** SO₂ and NOₓ oxidize to H₂SO₄ and HNO₃; neutralization by NH₃ and dust; marine vs. continental precipitation chemistry.
- **Long-range transport:** intercontinental dust (Saharan dust fertilizing the Amazon), Arctic haze, Asian dust reaching North America.

## 15. Numerical Weather Prediction

### 15.1 Governing equations

NWP integrates the primitive equations on a discrete grid:

- Horizontal momentum (with Coriolis, pressure gradient, friction)
- Continuity/mass conservation
- Thermodynamic equation (first law + latent heating)
- Moisture equation (water vapor conservation with phase changes)
- Equation of state (ideal gas)

The hydrostatic approximation is valid below ~10 km; non-hydrostatic models resolve convection explicitly. Modern models also include aerosol transport, surface schemes, and interactive chemistry.

### 15.2 Discretization and grids

Models discretize space (finite difference, finite volume, spectral) and time (semi-Lagrangian advection, leapfrog/RK schemes). Grid types:

- **Global models:** cubed-sphere, icosahedral, lat–lon with polar filters, or spectral (ECMWF IFS uses cubic octahedral).
- **Regional models (LAMs):** nested domains with boundary conditions from global models; convection-permitting resolution (~1–3 km) resolves deep convection explicitly.

Horizontal resolutions: global ~9–25 km, regional ~1–5 km, convection-permitting ~1 km. Vertical levels: 60–140.

### 15.3 Data assimilation

Because the atmosphere is chaotic, initial conditions must be precise. **Data assimilation** combines observations (satellites, radiosondes, surface stations, aircraft, radar, buoys) with model forecasts via:

- **3D-Var:** minimize J(x) = (x−x_b)ᵀB⁻¹(x−x_b) + (y−H(x))ᵀR⁻¹(y−H(x))
- **4D-Var:** extends over a time window, fitting observations to the model trajectory.
- **Ensemble Kalman filter (EnKF):** flow-dependent background error covariance from ensemble spread.
- **Hybrid methods:** combine climatological and flow-dependent covariances.

Observations are bias-corrected, quality-controlled, and thinned to avoid correlated errors.

### 15.4 Parameterization

Sub-grid processes (convection, boundary-layer turbulence, cloud microphysics, radiation, orography) cannot be resolved and are parameterized:

- **Convective parameterization:** mass-flux schemes (Tiedtke, Kain–Fritsch) or scale-aware schemes that turn off as resolution increases.
- **Planetary boundary layer:** non-local K schemes (Hong–Pan, MYNN).
- **Microphysics:** bulk (single/double moment) or bin schemes.
- **Radiation:** two-stream approximations for shortwave and longwave fluxes.

### 15.5 Ensemble forecasting and predictability

The atmosphere's chaotic nature (Lyapunov timescale ~2 weeks for synoptic scales) limits deterministic predictability. **Ensemble prediction systems** run multiple forecasts with perturbed initial conditions (breeding vectors, singular vectors, stochastic physics) and boundary conditions, producing probabilistic forecasts. Spread-skill relationships quantify reliability; ensemble mean outperforms deterministic forecasts beyond ~3 days.

### 15.6 Verification and predictability limits

Forecast skill is measured by anomaly correlation coefficient (ACC), RMSE, Brier scores, and reliability diagrams. Skill decreases with lead time and is highest for large-scale features (500 hPa heights) and lowest for precipitation and severe weather.

## 16. Severe Weather and Climate of Extremes

Severe weather (tornadoes, hail, damaging winds, flash floods, derechos) occurs in environments with high CAPE and shear. Climatology:

- **Tornado Alley** (US Great Plains): peak in April–June; ~1200 tornadoes/year in the US.
- **Hurricane season:** Atlantic June–November, peak September; ~14 named storms, ~7 hurricanes, ~3 major per year (1991–2020 average).
- **Derechos:** most common in the US Midwest/Ohio Valley in summer.
- **Heatwaves:** prolonged extreme temperatures; the 2003 European heatwave killed ~70,000.
- **Flash floods:** most deadly US weather hazard; small-scale convective extremes.

Climate change is loading the dice on extremes: warmer air holds ~7% more moisture per °C (Clausius–Clapeyron), intensifying heavy precipitation; thermodynamic environments for severe storms are shifting poleward; tropical cyclone intensity is increasing though frequency trends are uncertain.

## Open Questions

1. **Tropical cyclone intensity predictability:** Can rapid intensification be forecast skillfully beyond 24–48 h? What ocean-atmosphere coupling limits intensity forecasts?
2. **Convective parameterization:** Can scale-aware schemes replace traditional parameterizations at convection-permitting resolution? How do entrainment assumptions affect storm morphology?
3. **Severe weather under climate change:** Will tornado frequency decrease while intensity increases (as some studies suggest)? How will hail and straight-line wind climatologies shift?
4. **Polar vortex dynamics:** How will stratospheric polar vortex disruption (SSWs) and Arctic amplification alter midlatitude weather regimes?
5. **Boundary-layer turbulence:** Can large-eddy simulations inform improved PBL parameterizations for stable conditions and complex terrain?
6. **Lightning and climate:** How will changes in aerosol loading and CAPE affect global lightning frequency and NOₓ production?
7. **Air pollution meteorology:** How will changing boundary-layer depths and ventilation coefficients alter future air-quality episodes in a warmer climate?

## Further Reading

- Wallace, J. M., & Hobbs, P. V. (2006). *Atmospheric Science: An Introductory Survey* (2nd ed.). Academic Press.
- Holton, J. R., & Hakim, G. J. (2013). *An Introduction to Dynamic Meteorology* (5th ed.). Academic Press.
- Stull, R. B. (2017). *Practical Meteorology: An Algebra-based Survey of Atmospheric Science*. University of British Columbia.
- Houze, R. A. (2014). *Cloud Dynamics* (2nd ed.). Academic Press.
- Emanuel, K. (2003). *Divine Wind: The History and Science of Hurricanes*. Oxford University Press.
- American Meteorological Society. *Glossary of Meteorology* (online).
- ECMWF. *IFS Documentation* (cy48r1). European Centre for Medium-Range Weather Forecasts.
- IPCC AR6 WGI (2021). *The Physical Science Basis*. Chapter 3 (Human Influence on the Climate System) and Chapter 11 (Weather and Climate Extreme Events).
