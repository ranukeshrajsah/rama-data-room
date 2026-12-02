---
title: "Atmospheric Chemistry: A Deep Treatment"
corpus_id: earth_science
corpus_path: complete_fields/earth_science/08_ATMOSPHERE_AND_CLIMATE/atmospheric_chemistry/atmospheric_chemistry_deep.md
document_type: document
last_reviewed: 2026-11-24
---
# Atmospheric Chemistry: A Deep Treatment

```yaml
authoring_agent: AG-W3F
date: 2026-11-24
status: first_pass
id: 08_ATMOSPHERE_AND_CLIMATE/atmospheric_chemistry/atmospheric_chemistry_deep
title: Atmospheric Chemistry
subject: atmospheric_chemistry
department: 08_ATMOSPHERE_AND_CLIMATE
word_count: 5137
units: SI (ppb/ppm mixing ratios; ppt where noted)
```






## 1. Introduction

Atmospheric chemistry is the study of the composition of air, the reactions that transform its constituents, and the budgets that connect emissions, chemistry, transport, and removal. It spans the entire atmospheric column — from the well-mixed troposphere where weather and air pollution live, through the tropopause region, into the stratosphere where ozone absorbs ultraviolet radiation — and it connects directly to climate (greenhouse gases, aerosols), biogeochemistry (nitrogen and sulfur cycles), and human health (particulate matter, ozone, acid deposition).

The field's central organizing idea is the **oxidizing capacity** of the atmosphere: the atmosphere is not a passive reservoir but a chemical reactor in which reduced compounds emitted at the surface — methane, carbon monoxide, volatile organic compounds, sulfur and nitrogen species — are progressively oxidized toward CO₂, H₂O, and nitric acid. The rate and selectivity of that oxidation determine air quality, the lifetime of greenhouse gases, and the radiative and cloud-forming properties of the atmosphere.

This treatise develops the subject systematically. Part I covers atmospheric composition and budgets. Part II covers tropospheric gas-phase chemistry: the radical cycles (OH, HO₂, NO₃), ozone chemistry, NOₓ–VOC photochemistry, and reservoir species such as PAN. Part III covers aerosol physics and chemistry: nucleation, growth, activation, secondary organic aerosol, and the major aerosol types. Part IV covers aerosol–climate interactions. Part V covers stratospheric chemistry and the ozone hole. Part VI covers tropospheric ozone and smog. Part VII covers acid deposition, the mercury cycle, persistent organic pollutants, air-quality indices, and emerging issues including wildfire smoke, dust, and geoengineering scenarios.

## 2. Atmospheric Composition and Budgets

### 2.1 Major and trace constituents

The atmosphere is ~78.08% N₂, 20.95% O₂, 0.93% Ar, with CO₂ now ~421 ppm and rising, and water vapor varying from ~4% in the tropics to <0.1% at high latitudes. Trace gases of chemical importance include CH₄ (~1900 ppb), N₂O (~336 ppb), O₃ (~30–40 ppb background tropospheric, up to 10 ppm stratospheric), CO (~100 ppb background), and hundreds of halocarbons, VOCs, and reduced nitrogen and sulfur species. Aerosols — particles and droplets from dust, sea salt, sulfate, nitrate, organic matter, black carbon, and bioaerosols — number ~10⁴ per cm³ in clean marine air to >10⁶ per cm³ in polluted urban air.

### 2.2 Residence times and budgets

A species' atmospheric lifetime τ against chemical loss is its inventory divided by its global sink. Long-lived species (CO₂, N₂O, CFCs, CH₄ partially) have τ of years to millennia; short-lived species (OH, NOₓ, SO₂, most VOCs) have τ of hours to days and are therefore regionally variable. Budgets are expressed as emissions − deposition − chemical loss = d(inventory)/dt, and must close globally when integrated over the atmosphere. The 'lifetime' concept breaks down for species with multiple loss pathways in different compartments (e.g. PAN, which thermally decomposes and is also removed by deposition).

### 2.3 The role of transport

Because most reactive species are short-lived, their distribution reflects the competition between chemical loss and transport. The Hadley circulation, the polar jet streams, and the interhemispheric exchange at the ITCZ set the transport timescales: the interhemispheric mixing time is ~1 year, so pollutants from the Northern Hemisphere largely stay north. Long-range transport of dust, biomass-burning aerosols, and mercury demonstrates that the atmosphere is a global chemical reactor, not a set of local ones.

A useful example is methane: emitted from wetlands, ruminants, rice agriculture, fossil-fuel extraction, and waste, it is removed almost entirely by OH oxidation (with a minor sink from soils and stratospheric loss). Its ~9-year lifetime means its concentration is set by the global balance between sources and the OH field — which is why methane trends are sensitive to both emission changes and to changes in oxidizing capacity. The same logic applies to N₂O (lifetime ~120 years, removed by stratospheric photolysis) and to most short-lived climate pollutants.

## 3. Tropospheric Gas-Phase Chemistry

### 3.1 The hydroxyl radical: the atmosphere's detergent

The hydroxyl radical OH is the dominant oxidant of the troposphere. Produced primarily by photolysis of ozone (O₃ + hν → O(¹D) + O₂; O(¹D) + H₂O → 2 OH) with a contribution from HO₂ + NO → OH + NO₂, OH reacts with nearly every reduced trace gas: CO + OH → CO₂ + H (which regenerates HO₂ via HO₂ formation), CH₄ + OH → CH₃ + H₂O (the rate-limiting step of methane oxidation), VOCs + OH → organic radicals that propagate chain oxidation. The global mean OH concentration (~10⁶ molecules cm⁻³) and its spatial distribution — highest in the tropical, high-UV, low-NOₓ free troposphere — set the lifetime of CH₄ (~9 years), CO (~2 months), and most VOCs (hours to days).

### 3.2 HOₓ, NOₓ, and ozone chemistry

The HOₓ family (OH + HO₂) cycles through reactions that interconvert OH and HO₂ while oxidizing CO and VOCs to CO₂ and organic acids. NOₓ (NO + NO₂) couples to HOₓ through HO₂ + NO → OH + NO₂ and OH + NO₂ → HNO₃ (a terminal sink for both families). Ozone O₃ is both produced and destroyed in the troposphere:

- **Production:** NO₂ + hν → NO + O; O + O₂ + M → O₃. This requires NOₓ and sunlight — the basis of photochemical smog.
- **Destruction:** O₃ + hν → O(¹D) (followed by H₂O → 2 OH, the OH source); O₃ + HO₂ → OH + 2 O₂; O₃ + NO → NO₂ + O₂ (the null cycle that recycles odd oxygen without net change).

The net ozone tendency depends on the NOₓ–VOC–HOₓ coupling: in clean regions, ozone is destroyed; in polluted regions with high NOₓ and VOCs, it is produced faster than it is destroyed — the 'ozone production efficiency' increases as NOₓ decreases until NOₓ becomes limiting.

### 3.3 NOₓ–VOC chemistry and peroxyacetyl nitrate

In polluted air, NOₓ and VOCs drive a radical chain that produces ozone and secondary pollutants. VOCs oxidize via OH to peroxy radicals (RO₂), which convert NO to NO₂ without consuming O₃ — providing the NO₂ that photolyzes to make O₃ while the net reaction converts VOC + NOₓ → organic nitrates + ozone. **PAN (peroxyacetyl nitrate)** is the canonical reservoir species: formed by CH₃C(O)O₂ + NO₂ → PAN, it thermally decomposes back to those reactants with a lifetime of hours to days depending on temperature — stable in the cold upper troposphere, unstable at warm surface temperatures. PAN transports NOₓ and VOC oxidation products far from their sources ('PAN as a carrier'), and its thermal decomposition is a key source of radicals in the upper troposphere where it enhances ozone production.

### 3.4 Nighttime and NO₃ chemistry

At night, NO₃ radicals (NO₂ + O₃ → NO₃ + O₂) replace OH as the dominant oxidant. NO₃ reacts rapidly with NO (NO₃ + NO → 2 NO₂, the null reaction that limits NO₃ buildup in polluted air) and with VOCs to form organic nitrates and peroxy radicals. N₂O₅, formed by NO₃ + NO₂ ⇌ N₂O₅, hydrolyzes on aerosol surfaces to produce HNO₃ — a major nighttime pathway for nitrate aerosol formation and for NOₓ removal. Nighttime NO₃ chemistry is essential for understanding nitrate aerosol, which is now a dominant component of fine particulate matter in many regions.

### 3.5 Halogen and other oxidants

In the marine boundary layer and polar regions, halogen radicals (Cl, Br, I) from sea-salt aerosol and biogenic sources provide an additional oxidation pathway — the 'bromine explosion' in polar spring drives ozone depletion at the surface. In the upper troposphere and stratosphere, ClO and BrO dominate ozone destruction (Part V). Oxygen atoms O(¹D) and O(³P) and the nitrate radical NO₃ are the other key oxidants; Cl atoms, though less abundant than OH, can oxidize methane and some VOCs in the marine boundary layer.

## 4. Aerosol Physics and Chemistry

### 4.1 Aerosol fundamentals

Aerosols are liquid or solid particles suspended in air, ranging from ~1 nm (nucleation mode) to >10 µm (coarse mode: dust, sea salt, pollen). Their size distribution is typically bimodal or trimodal: a nucleation mode (<30 nm), an Aitken/accumulation mode (~30–300 nm), and a coarse mode (>1 µm). Number, surface area, and mass distributions differ — the accumulation mode dominates surface area and mass for fine particles and is most relevant for cloud condensation nuclei (CCN) and radiative effects.

### 4.2 Nucleation, condensation, and coagulation

New particles form by **nucleation**: gas-phase clusters of sulfuric acid (H₂SO₄), ammonia, and organic molecules reach a critical size (~1–2 nm) and become stable particles. Nucleation rates are highest in the upper troposphere and in polluted boundary layers with high precursor concentrations; the mechanism (classical binary nucleation of H₂SO₄–H₂O vs. ternary involving NH₃ and organics vs. ion-induced) is still an active research area. Particles then grow by **condensation** of low-volatility vapors (H₂SO₄, organics, nitric acid) and by **coagulation** — Brownian collisions that merge particles, transferring number to larger sizes while conserving mass. Coagulation is the dominant sink for the smallest particles and a major pathway for forming accumulation-mode particles.

### 4.3 Hygroscopic growth and CCN activation

Aerosols take up water according to their composition: sulfate, nitrate, and sea-salt are hygroscopic (water-soluble), while soot, dust, and organics are less so. Hygroscopic growth factors (the ratio of wet to dry diameter at a given relative humidity) determine how particles scatter light and how readily they activate as cloud droplets. **CCN activation** occurs when a particle's wet diameter exceeds a critical radius that depends on the supersaturation — particles with more soluble material activate at lower supersaturation. The CCN spectrum (number activated vs. supersaturation) is a key input to cloud models.

### 4.4 Secondary organic aerosol (SOA)

Organic aerosols are among the most abundant and least understood aerosol components. **Primary organic aerosol (POA)** is emitted directly (vehicle exhaust, cooking, biomass burning). **Secondary organic aerosol (SOA)** forms in the atmosphere when VOC oxidation products — multifunctional carbonyls, acids, and peroxides with low volatility — condense onto existing particles or nucleate new ones. SOA can constitute 50–90% of organic aerosol mass depending on region and season; its formation depends on NOₓ levels (high-NOₓ chemistry produces different products than low-NOₓ), oxidant availability, and the presence of ammonia and water. Oxidation can also **age** particles, making them more oxidized, more hygroscopic, and more likely to activate as CCN.

### 4.5 Aerosol optical properties and wet removal

Aerosol radiative effects depend on size, composition, and morphology through the aerosol optical depth (AOD) — the integral of extinction over the column. Mie theory describes scattering and absorption for particles comparable to or smaller than the wavelength of light; coarse-mode dust scatters strongly at visible wavelengths while fine-mode sulfate scatters most efficiently near 0.5 µm. Absorption by black carbon is spectrally flat ('brown carbon' from biomass burning absorbs preferentially in the UV/blue), and non-spherical dust particles require T-matrix or discrete-dipole methods rather than Mie theory.

Aerosols are removed by **wet deposition** — incorporation into cloud droplets and ice crystals that fall as precipitation — and **dry deposition** — gravitational settling, turbulent diffusion to surfaces, and chemical uptake. Wet deposition is the dominant sink for soluble species (sulfate, nitrate, mercury, POPs) and is parameterized in models through below-cloud scavenging coefficients and in-cloud nucleation; its efficiency depends on aerosol size (accumulation-mode particles are scavenged most efficiently), precipitation intensity, and whether the aerosol activates as CCN.

### 4.6 Black carbon, dust, and sea salt

**Black carbon (BC)** — soot from incomplete combustion — absorbs sunlight strongly across the spectrum, warms the atmosphere where it resides, darkens snow and ice when deposited (accelerating melt), and provides surfaces for condensation of semi-volatile organics ('BC coatings'). **Dust** from arid regions carries iron and other nutrients that fertilize oceans and forests downwind, scatters and absorbs radiation, serves as CCN and ice-nucleating particles (INP), and can be transported thousands of kilometres. **Sea salt** aerosol, generated by wave breaking, is a major source of coarse-mode particles and CCN in remote marine regions; its size and composition shift with wind speed and sea-surface temperature.

### 4.7 Ice-nucleating particles and mixed-phase clouds

A separate and less-understood aerosol role is **ice nucleation**: certain aerosols — primarily dust, some organics, and biological particles (bacteria, fungal spores) — can nucleate ice crystals in supercooled clouds at temperatures between ~0 and −38 °C. Ice-nucleating particles (INP) control the glaciation of mixed-phase clouds, which affects precipitation efficiency, cloud lifetime, and the radiation budget. The concentration of INP is typically ~1 per litre of air — orders of magnitude below CCN concentrations — making ice nucleation a rare but consequential process. The identity and abundance of atmospheric INP remain active research frontiers, with implications for both weather prediction and climate.

## 5. Aerosol–Climate Interactions

### 5.1 The direct effect

Aerosols scatter and absorb solar radiation. Sulfate and organic aerosols scatter (cooling, negative radiative forcing ~−0.5 W m⁻² globally), while black carbon absorbs (warming, ~+0.3 W m⁻²). The net direct effect is a cooling of roughly −0.2 to −0.4 W m⁻² — partially offsetting greenhouse warming. The spatial pattern matters: pollution aerosols are concentrated over industrial regions, producing localized cooling that can affect regional climate and monsoon circulation.

### 5.2 Cloud-mediated effects (indirect effects)

Aerosols act as CCN, increasing cloud droplet number concentration and decreasing droplet size for a given liquid water content — the **Twomey effect** (first indirect effect), which increases cloud albedo (negative forcing, ~−0.4 W m⁻²). Smaller droplets also reduce collision-coalescence efficiency and prolong cloud lifetime — the **cloud-lifetime effect** (second indirect effect), also cooling but more uncertain. The **semi-direct effect** occurs when absorbing aerosols (black carbon) heat the air, evaporate cloud droplets, and reduce cloud cover — a warming effect that can offset the cooling from scattering aerosols. The net aerosol–cloud forcing remains the largest uncertainty in climate sensitivity.

### 5.3 Aerosol–radiation–cloud coupling in models

Representing aerosol–cloud interactions in climate models requires coupling aerosol microphysics (nucleation, growth, activation) with cloud microphysics (droplet formation, precipitation) — a computationally expensive and physically uncertain problem. Different models produce widely different estimates of aerosol forcing, which is why aerosol–cloud interactions are the leading source of spread in projected 21st-century warming.

## 6. Stratospheric Chemistry

### 6.1 The ozone layer and Chapman cycle

Stratospheric ozone is produced by the Chapman cycle: O₂ photolyzed by UV-C (<242 nm) produces O atoms; O + O₂ + M → O₃ + M. Ozone absorbs UV-B and UV-C (O₃ + hν → O(¹D) + O₂), protecting the surface from damaging radiation. Without catalytic loss, the Chapman cycle alone would produce ~10× more ozone than observed — the observed balance requires catalytic destruction cycles.

### 6.2 Catalytic ozone destruction

Several catalytic cycles destroy ozone. The **HOₓ cycle** (OH + O₃ → HO₂ + O₂; HO₂ + O₃ → OH + 2 O₂) operates throughout the stratosphere. The **NOₓ cycle** (NO + O₃ → NO₂ + O₂; NO₂ + hν → NO + O; net O₃ + hν → O₂ + O) operates in the upper stratosphere. The **ClOₓ cycle** (ClO + O → Cl + O₂; Cl + O₃ → ClO + O₂) and the **BrOₓ cycle** (analogous) dominate in the lower stratosphere and polar regions. The ClO dimer cycle (ClO + ClO + M → Cl₂O₂ + M; Cl₂O₂ + hν → Cl + ClO + O₂; 2Cl + 2O₃ → 2ClO + 2O₂) is particularly efficient at cold temperatures.

### 6.3 The ozone hole

The polar vortex — a stratospheric circulation isolated by strong winds around the pole in winter — is essential: it traps cold air, allows PSCs to form, and prevents mixing with ozone-rich midlatitude air. As spring sunlight returns, the photolytic activation of chlorine on PSC surfaces drives rapid ozone loss on the vortex-averaged scale; the loss is so efficient that ozone can be completely destroyed in the lower stratosphere over Antarctica. Denitrification (removal of HNO₃ as nitric acid trihydrate or by sedimentation of PSC particles) prolongs the depletion by removing the NOₓ that would otherwise deactivate ClO.

In the Arctic, the vortex is weaker and warmer, so ozone loss is smaller and more variable — but Arctic amplification of climate change (polar warming) is actually cooling the stratosphere in some regions, potentially increasing PSC frequency and Arctic ozone depletion even as the Antarctic hole recovers.

In polar spring, when temperatures drop below ~195 K, **polar stratospheric clouds (PSCs)** form — nitric acid trihydrate and ice particles that provide surfaces for heterogeneous chemistry. On PSC surfaces, reservoir species (HCl, ClONO₂) are converted to active chlorine (Cl₂, ClO) via reactions like ClONO₂ + HCl → Cl₂ + HNO₃. When sunlight returns, Cl₂ photolyzes and the ClOₓ cycle destroys ozone catalytically — each chlorine atom destroying ~10⁵ ozone molecules before being removed. This produces the Antarctic ozone hole (up to 60% depletion in October) and a smaller Arctic depletion. The **Montreal Protocol** (1987) phased out CFCs and other ozone-depleting substances, and stratospheric chlorine is now declining — the ozone hole is expected to recover by mid-century, though climate change (a colder stratosphere from greenhouse cooling) can temporarily offset recovery.

### 6.4 Montreal Protocol and recovery

The Montreal Protocol (1987) and its amendments phased out CFCs, halons, carbon tetrachloride, and methyl bromide — the anthropogenic sources of stratospheric chlorine and bromine. Because CFCs have lifetimes of 50–100 years, stratospheric chlorine peaked around 2000 and is now declining at ~0.8% per year; the Antarctic ozone hole is expected to return to 1980 levels around 2060–2070, though bromine from very-short-lived substances (VSLS) and climate-change effects on stratospheric temperature introduce uncertainties. The Protocol is widely regarded as the most successful international environmental treaty, demonstrating that scientific understanding can drive effective global action.

## 7. Tropospheric Ozone and Smog

### 7.1 Photochemical smog

Tropospheric ozone is not emitted directly but produced photochemically from NOₓ and VOCs in sunlight — the 'photochemical smog' of Los Angeles, Mexico City, and many Asian cities. The mechanism: VOCs + OH → peroxy radicals → convert NO to NO₂ → NO₂ photolyzes → O₃. The result is a pollutant that peaks in the afternoon, extends downwind of sources, and harms vegetation, materials, and human health. Ozone is also a greenhouse gas (~0.4 W m⁻² forcing) and a key oxidant in the troposphere.

### 7.2 Historical episodes and control

The **London smog** of the 1950s was primarily a sulfurous ('reducing') smog from coal combustion — SO₂ oxidized to sulfate aerosol, producing acidic fog and thousands of deaths. The **Los Angeles smog** of the 1950s–1970s was photochemical ('oxidizing') smog from automobile NOₓ and VOCs. Control strategies differed: sulfur controls for London, NOₓ and VOC controls for Los Angeles. Modern episodes in Delhi, Beijing, and other megacities combine both types with extreme particulate pollution.

### 7.3 Ozone in the free troposphere

In the free troposphere, ozone is produced by the oxidation of CH₄ and CO in the presence of NOₓ transported from the boundary layer, and by lightning NOₓ in the tropics. Its distribution — a maximum in the upper troposphere — reflects the competition between production (NOₓ–VOC chemistry) and loss (HOₓ and deposition). Stratosphere–troposphere exchange injects ozone-rich stratospheric air into the upper troposphere, contributing to the background ozone that has been rising in recent decades.

The tropospheric ozone budget is thus a three-way competition: stratospheric input (a declining source as the ozone hole recovers), in situ chemical production (increasing with NOₓ and VOC emissions and with climate-driven changes in humidity and transport), and deposition to surfaces. Disentangling these terms — and attributing observed ozone trends to each — is a major goal of atmospheric chemistry, with direct implications for both air quality and climate forcing.

### 7.4 Ozone as a climate and health problem

Tropospheric ozone illustrates the dual role of atmospheric chemistry: it is simultaneously a pollutant (the dominant component of photochemical smog, harmful to human health and crops), a greenhouse gas (radiative forcing ~0.4 W m⁻²), and a chemical oxidant (the HOₓ–NOₓ–O₃ system that cleans the atmosphere). Managing ozone thus requires balancing air-quality goals (reduce surface ozone) against climate considerations (reduce free-tropospheric ozone where it warms) — a tension that makes ozone control strategy one of the more subtle problems in atmospheric policy.

## 8. Acid Deposition

### 8.1 Sulfur and nitrogen chemistry

Acid deposition ('acid rain') results from the oxidation of SO₂ and NOₓ to sulfuric and nitric acids, which deposit as wet (rain, snow, fog) or dry (gases, aerosols) deposition. SO₂ from coal combustion and smelting oxidizes via gas-phase (OH) and aqueous-phase (H₂O₂, O₃ in cloud droplets) pathways to H₂SO₄; NOₓ from combustion oxidizes to HNO₃. The acids lower the pH of precipitation (unpolluted rain is ~pH 5.6 from dissolved CO₂) and of receiving waters and soils.

### 8.2 Effects and critical loads

Acid deposition acidifies lakes and streams (harmful below pH ~5), mobilizes toxic aluminum from soils, damages forests (through soil nutrient depletion and direct foliar injury), and corrodes buildings and monuments. The concept of **critical load** — the deposition rate below which significant harmful effects do not occur — guides regulation; critical loads for sulfur and nitrogen are exceeded across large areas of Europe and eastern North America, though SO₂ emissions have declined substantially since the 1980s under the Convention on Long-Range Transboundary Air Pollution.

Two nuances matter for modern acid deposition. First, **nitrogen saturation**: ecosystems have a finite capacity to retain deposited nitrogen; once exceeded, excess N leaches to waterways as nitrate, acidifies soils, and shifts species composition — a problem now exceeding sulfur in many regions. Second, **buffering**: soils and bedrock with carbonate minerals (limestone, marble) neutralize acid deposition, so the same deposition causes damage in granitic, base-poor catchments but little effect in limestone regions — a geological control on vulnerability that maps directly onto the critical-load framework.

## 9. Mercury and Persistent Organic Pollutants

### 9.1 The mercury cycle

Mercury (Hg) is emitted as elemental Hg⁰ (from coal combustion, artisanal gold mining, volcanic activity), which has a ~1-year atmospheric lifetime and can be transported globally. Hg⁰ is oxidized to Hg²⁺, which deposits to surfaces; in aquatic systems, sulfate-reducing bacteria methylate it to methylmercury (MeHg), which biomagnifies through food webs to toxic levels in predatory fish. Atmospheric mercury deposition is now recognized as the dominant source of MeHg to remote ecosystems — a global contaminant problem requiring international control (the Minamata Convention).

### 9.2 Persistent organic pollutants (POPs)

POPs — pesticides (DDT, chlordane), industrial chemicals (PCBs), and unintentional byproducts (dioxins, furans) — are semi-volatile, resistant to degradation, and transported globally by atmospheric circulation. The 'grasshopper effect' or 'global distillation' describes their successive evaporation and condensation as they move poleward, concentrating in cold regions. The Stockholm Convention restricts production; atmospheric monitoring (e.g., at remote stations) tracks their long-range transport and degradation.

POPs also undergo **atmospheric oxidation**: OH radicals attack them during transport, producing degradation products that may be more or less toxic than the parent — an active area of research because the products can dominate exposure in remote regions where the parent has degraded. Their cycling couples the atmosphere to oceans and soils: deposition to the ocean followed by volatilization creates a 'shuttling' effect that prolongs their environmental persistence.

## 10. Air-Quality Indices and Standards

### 10.1 Criteria pollutants and AQI

The **Air Quality Index (AQI)** converts concentrations of criteria pollutants — PM₂.₅ (fine particles ≤2.5 µm), PM₁₀, O₃, NO₂, SO₂, CO — into a 0–500 scale with breakpoints for 'Good' through 'Hazardous'. The AQI is designed to communicate health risk simply, but it masks the different sources and chemistry of the pollutants it aggregates. Standards differ by jurisdiction: the WHO guidelines are more stringent than US EPA standards, which are more stringent than those of many developing countries — reflecting different health-impact assessments and economic considerations.

### 10.2 Exposure and health

Particulate matter is the largest air-pollution health burden: PM₂.₅ penetrates deep into the lungs and bloodstream, causing cardiovascular and respiratory disease, lung cancer, and premature death; the WHO estimates ~4 million premature deaths annually from ambient PM₂.₅. Ozone causes respiratory irritation and reduced lung function; NO₂ and SO₂ contribute to acid aerosol and respiratory effects; CO binds hemoglobin and reduces oxygen transport at high concentrations. Vulnerable populations — children, the elderly, and those with pre-existing conditions — bear disproportionate burdens.

## 11. Emerging Issues

### 11.1 Wildfire smoke

Wildfires inject massive quantities of PM₂.₅, CO, VOCs, and brown carbon into the atmosphere, creating plumes that can travel thousands of kilometres and expose populations far from the fire. Smoke aerosols absorb and scatter radiation, affect cloud microphysics, and deposit nutrients and toxins on ecosystems. The increasing frequency and intensity of wildfires — driven by climate change, land-use change, and fire-suppression policy — is making smoke a growing transboundary air-quality and climate problem. Pyrogenic organic aerosols are chemically complex and their climate effects remain poorly constrained.

Smoke chemistry differs fundamentally from urban pollution: it is rich in oxygenated organic aerosols, levoglucosan and other biomass-burning tracers, and nitrogen oxides released from combustion, but it also contains large quantities of primary organic aerosol that is already oxidized — so its aging and CCN activity differ from fresh anthropogenic emissions. The net radiative effect of smoke is uncertain: scattering cools, absorbing brown carbon warms, and cloud interactions can go either way.

### 11.2 Dust storms

Large dust storms transport mineral aerosol from deserts to oceans and continents — the Sahara-to-Amazon nutrient transport is a major biogeochemical flux. Dust aerosols scatter and absorb radiation, act as CCN and INP, and carry pathogens, pesticides, and heavy metals. Changing land use, drought, and wind patterns are altering dust emission and transport patterns, with implications for air quality (PM₁₀ exceedances in cities downwind of deserts), ocean fertilization, and cloud properties.

### 11.3 Geoengineering scenarios

Stratospheric aerosol injection (SAI) — the most studied solar radiation management proposal — would inject sulfate aerosol precursor (SO₂ or H₂SO₄) into the stratosphere to mimic volcanic cooling. The chemistry involves SO₂ oxidation to H₂SO₄, particle growth to ~0.5 µm, and sedimentation on ~1–2 year timescales. Modeled effects include ~1–2 K global cooling, altered precipitation patterns, stratospheric ozone depletion (via heterogeneous chemistry on the injected particles), and termination shock if injection stops abruptly. The uncertainties — efficacy, side effects, governance, and moral hazard — make SAI a deeply contested research area rather than a policy option.

## 12. The Atmospheric Oxidizing Capacity

The **oxidizing capacity** of the atmosphere — its ability to remove reduced compounds — is set by the integrated OH concentration, the HOₓ–NOₓ–VOC coupling, and the availability of oxidants (O₃, NO₃, halogens) in different regions. It varies by orders of magnitude: highest in the tropical free troposphere (high UV, low NOₓ, high OH), lowest in polluted boundary layers (high NOₓ titrates OH, VOCs consume it) and in the winter polar boundary layer (low UV). Changes in oxidizing capacity — driven by NOₓ controls, VOC emissions, climate change, and stratospheric ozone trends — affect the lifetime of CH₄ (a greenhouse gas), the production of secondary pollutants, and the removal of mercury and POPs. Understanding and predicting oxidizing capacity is a central goal of atmospheric chemistry research.

The concept extends beyond OH. In the remote marine boundary layer, halogen radicals (Cl, Br, I) oxidize methane and dimethyl sulfide; in the upper troposphere, OH and NO₃ dominate; in the stratosphere, O(¹D), ClO, and BrO control ozone; and at the surface, heterogeneous oxidants (e.g. on dust or aerosol surfaces) provide additional pathways. The atmosphere's total oxidizing capacity is thus a sum over regions and oxidants — and it is what ultimately determines whether emitted reduced compounds are cleaned up in days or persist for decades.

## 13. Observation and Modeling

### 13.1 Observational platforms

Atmospheric chemistry is constrained by a hierarchy of measurements. **Surface networks** provide continuous records of O₃, NO₂, SO₂, CO, PM₂.₅, and speciated VOCs at thousands of sites; **satellites** retrieve column abundances and profiles of O₃ (OMI, TROPOMI, MLS), NO₂, SO₂, HCHO (a VOC oxidation product), CO, CH₄, CO₂ (GOSAT, OCO-2), aerosols (MODIS, VIIRS), and mercury — enabling global budgets that were impossible a generation ago. **Aircraft** (research platforms and commercial airliner-based IAGOS) sample the free troposphere; **balloon-borne instruments** profile stratospheric chemistry; and **laboratory chamber studies** measure the rate constants and product yields of individual reactions — the foundation of chemical mechanisms.

### 13.2 Chemical transport models

Chemical transport models (CTMs) combine meteorological fields (winds, temperature, humidity) with chemical mechanisms and deposition schemes to simulate the evolution of pollutants. Mechanisms range from detailed explicit chemistry (hundreds of species, thousands of reactions, e.g. the Master Chemical Mechanism for urban VOCs) to reduced mechanisms tuned for specific problems. CTMs are used for source attribution, policy assessment (e.g. evaluating NOₓ control strategies), and interpreting satellite observations. Their major uncertainties — emissions inventories, chemical mechanisms, deposition, and sub-grid transport — propagate directly into air-quality and climate projections.

### 13.3 Rate constants and chemical kinetics

Gas-phase reaction rates follow Arrhenius kinetics k = A exp(−E_a/RT), with temperature dependences that matter enormously: a reaction twice as fast at 298 K may be ten times faster at 220 K in the upper troposphere. Many key reactions have been measured over decades of laboratory work, but uncertainties remain for radical-radical reactions, heterogeneous reactions on aerosol surfaces, and the product distributions of complex VOC oxidation — each of which propagates into model predictions.

## 14. Open Questions

1. What controls the rate and mechanism of aerosol nucleation — the largest uncertainty in aerosol number and thus in cloud condensation nuclei and climate forcing?
2. How will the atmospheric oxidizing capacity change under combined NOₓ controls, VOC emission changes, and climate warming — and what are the implications for methane lifetime and air quality?
3. Can secondary organic aerosol formation be predicted from first principles given the complexity of VOC oxidation chemistry and the role of NOₓ, water, and ammonia?
4. What are the full climate and air-quality implications of increasing wildfire smoke, dust storms, and other transboundary aerosol sources?
5. Is stratospheric aerosol injection technically feasible, and what are its irreversible side effects on ozone, precipitation, and the stratosphere?
6. How will mercury and POP cycling respond to changing deposition patterns, land use, and climate — and can international controls reduce ecosystem exposure?

## 15. Further Reading

- Seinfeld, J. H. and Pandis, S. N. (2016). *Atmospheric Chemistry and Physics* (3rd ed.). Wiley.
- Brasseur, G. P. and Solomon, S. (2005). *Aeronomy of the Middle Atmosphere* (3rd ed.). Springer.
- Jacob, D. J. (1999). *Introduction to Atmospheric Chemistry*. Princeton University Press.
- Finlayson-Pitts, B. J. and Pitts, J. N. (2000). *Chemistry of the Upper and Lower Atmosphere*. Academic Press.
- IPCC (2021). *Climate Change 2021: The Physical Science Basis*. Cambridge University Press.
- US EPA (2023). *Air Quality Criteria Documents* and *Technical Support Documents*.
- WMO (2023). *Scientific Assessment of Ozone Depletion*.
- Andreae, M. O. and Rosenfeld, D. (2008). 'Aerosol–cloud–precipitation interactions'. *Earth-Sci. Rev.*
