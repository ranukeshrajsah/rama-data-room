---
title: Water Use Efficiency in Plants
corpus_id: plants
domain: 07_plant_physiology
subdomain: water_relations
topic: water_use_efficiency
document_type: mechanism
biological_scale: organismal — ecosystem
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/water_relations/water_use_efficiency.md
---

**Water use efficiency** (WUE) is the ratio of plant productivity or carbon gain to water loss, expressed either at the leaf level as the ratio of photosynthesis to transpiration (A/E) or at the whole-plant/ecosystem level as biomass or yield produced per unit water consumed or transpired. WUE integrates the three core processes of plant gas exchange — photosynthetic CO₂ uptake, stomatal conductance, and hydraulic supply — and is therefore both a key determinant of plant performance in water-limited environments and a focal trait in crop improvement and ecosystem water-cycle research.

## Definitions and measures

Several distinct measures are used, and they are not interchangeable:

- **Instantaneous leaf-level WUE**: the ratio A/E (μmol CO₂ m⁻² s⁻¹ per mmol H₂O m⁻² s⁻¹), measured by gas exchange. Because both gases diffuse through the same stomatal pore, A/E is strongly influenced by the intercellular CO₂ concentration (cᵢ) and boundary-layer conditions.
- **Integrated (daily or seasonal) WUE**: total carbon assimilated per unit water transpired or evaporated over a defined period. More robust for ecological and agricultural comparisons but requires cumulative measurements.
- **Whole-plant WUE**: biomass (or yield) increment divided by water transpired (sometimes total water including soil evaporation, in which case it is more precisely **water productivity**).
- **Intrinsic water use efficiency (WUE<sub>i</sub>)**: the ratio A/g<sub>s</sub> (photosynthesis per unit stomatal conductance), which removes the effect of the humidity gradient driving transpiration and isolates the CO₂-versus-H₂O trade-off at the stomatal level. WUE<sub>i</sub> is approximately proportional to cᵢ/cₐ behavior and is widely used in stable-carbon-isotope studies.

## The physiology behind WUE

At the leaf level, WUE is governed by the relationship between the CO₂ and H₂O diffusion pathways. Both gases enter through stomata, but CO₂ additionally dissolves in mesophyll water films and diffuses to chloroplasts (mesophyll conductance, *g*<sub>m</sub>), while H₂O evaporates from wet cell walls into substomatal cavities and exits through the same pores. The ratio of internal to ambient CO₂ (cᵢ/cₐ) — the **ci/ca ratio** — is the central determinant of leaf-level WUE: plants that maintain lower cᵢ (more closed stomata or more efficient CO₂ capture) achieve higher WUE.

Because atmospheric CO₂ (~420 ppm, rising) is far below the CO₂ concentration at which photosynthesis saturates, and because the diffusivity of CO₂ in air is ~1.6 times lower than that of water vapor, every increment of stomatal opening that admits CO₂ admits proportionally more water vapor. This asymmetry is why photosynthesis is typically CO₂-limited while transpiration is often near its evaporative demand.

## Photosynthetic pathways and WUE

The photosynthetic pathway strongly determines WUE:

- **C3 plants** operate with cᵢ/cₐ ≈ 0.7 and moderate WUE. Under drought, stomatal closure lowers cᵢ further, which in C3 plants also increases the oxygenation-to-carboxylation ratio of RuBisCO and worsens photorespiration (see `photosynthesis/photorespiration.md`) — a double penalty.
- **C4 plants** concentrate CO₂ at RuBisCO via the C4 cycle, achieving cᵢ (at the bundle-sheath chloroplast) high enough to nearly suppress photorespiration and support high photosynthetic rates at lower stomatal conductance. C4 crops (maize, sorghum, sugarcane) consequently exhibit substantially higher WUE than C3 cereals under warm, sunny conditions.
- **CAM plants** open stomata at night when evaporative demand is minimal, achieving the highest WUE of all photosynthetic types — an adaptation to arid environments at the cost of lower maximum photosynthetic rates.

## Environmental modulation

- **Vapor pressure deficit (VPD)**: high VPD increases the transpiration gradient at a given stomatal aperture, lowering instantaneous WUE even when cᵢ is unchanged. Stomata partially close in response, mitigating but not eliminating the effect.
- **Temperature**: warming increases evaporative demand and, in C3 plants, increases photorespiration relative to carboxylation; both effects reduce WUE. C4 photosynthesis is less temperature-sensitive, giving C4 plants a growing advantage under warming — a key consideration for crop adaptation.
- **Light**: at low light, photosynthesis is light-limited while transpiration continues, lowering WUE; WUE peaks at intermediate light.
- **Nutrient status**: nitrogen limitation reduces photosynthetic capacity (Rubisco is N-rich) more than it reduces stomatal conductance, lowering WUE. Potassium deficiency impairs stomatal regulation and reduces WUE.
- **Atmospheric CO₂**: rising CO₂ tends to increase WUE because photosynthesis rises (CO₂ fertilization) while stomatal conductance declines (stomatal closure response). This "CO₂-induced WUE increase" is well documented in free-air CO₂ enrichment (FACE) experiments, though the magnitude varies among species.

## Genotypic and genetic variation

WUE varies substantially among genotypes and is a heritable trait in crops. Breeding programs have targeted WUE indirectly through carbon-isotope discrimination (δ¹³C), which correlates with WUE<sub>i</sub>: plants with higher WUE discriminate less against the heavier ¹³C isotope because they maintain lower cᵢ. However, selecting directly for high WUE is complicated by the yield–WUE trade-off: genotypes with very high WUE often achieve it through low stomatal conductance, which also limits photosynthesis and yield under favorable conditions. Modern approaches attempt to decouple these by targeting mesophyll conductance, photosynthetic capacity, or root hydraulics rather than stomatal conservatism alone.

## Ecosystem and agricultural significance

At ecosystem scale, WUE determines how much carbon ecosystems sequester per unit water consumed — a critical parameter for predicting terrestrial carbon uptake under drought and climate change. Ecosystem WUE has risen globally over recent decades, partly due to CO₂ fertilization and partly due to warming-induced increases in evaporative demand that reduce water loss relative to carbon gain in some analyses (estimates vary and remain debated). In agriculture, WUE translates directly to yield stability: crop WUE improvements of even 10–20% can substantially reduce irrigation demand in water-limited regions, motivating ongoing breeding and management research.

## Measurement considerations

Accurate WUE measurement requires care: instantaneous A/E ratios are noisy and sensitive to cuvette conditions; gravimetric or lysimeter-based whole-plant measurements integrate over days but miss nocturnal transpiration (significant in some species, e.g., C3 plants losing ~5–10% of daily water at night under some conditions). Stable-isotope approaches provide integrated estimates over the period of tissue growth but conflate WUE with mesophyll conductance and water-source mixing. No single measure captures the full complexity, and comparisons across studies require attention to which definition was used.

## Crop improvement for water use efficiency

Improving WUE is a major goal of crop breeding and management:

- **C4 introduction**: introducing C4 traits into rice could improve WUE by ~30–50% in hot environments — a major international effort.
- **Stomatal optimization**: selecting for optimal stomatal conductance — high enough for photosynthesis, low enough for water conservation.
- **Mesophyll conductance**: improving gₘ could increase photosynthesis without increasing transpiration.
- **Root architecture**: deeper roots access more water; shallower roots may be more efficient in irrigated systems.
- **Stay-green**: maintaining photosynthetic capacity during grain filling improves WUE.
- **Management**: deficit irrigation, mulching, and precision water application improve field WUE.

The challenge is that WUE improvements often trade against yield potential — the same traits that conserve water may limit photosynthesis under favorable conditions. The goal is "yield WUE" — improving yield per unit water, not just WUE per se.

## WUE and yield stability

Improving WUE is a major goal for rainfed agriculture where water is the primary yield-limiting factor. However, WUE improvements often trade against yield potential — genotypes with very high WUE may achieve it through low stomatal conductance, which also limits photosynthesis under favorable conditions. The goal is "yield WUE" — improving yield per unit water, not just WUE per se. This requires decoupling WUE from yield — e.g., improving mesophyll conductance, photosynthetic capacity, or root hydraulics rather than stomatal conservatism alone.

## WUE and crop breeding

Breeding for WUE is complicated by the yield–WUE trade-off: high WUE often comes at the cost of photosynthetic capacity. Modern approaches target mesophyll conductance, photosynthetic capacity, and root hydraulics rather than stomatal conservatism — attempting to decouple WUE from yield penalty. Stable-isotope discrimination (δ¹³C) is used as a proxy for WUE in breeding programs.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Farquhar, G.D., Ehleringer, J.R., and Hubick, K.T. (1989). Carbon isotope discrimination and photosynthesis. *Annual Review of Plant Physiology and Plant Molecular Biology* 40: 503–537.
- Flexas, J. et al. (2013). Mesophyll diffusion conductance to CO₂: an unappreciated central player in photosynthesis. *New Phytologist* 199: 578–600.
- Condon, A.G. et al. (2004). Improving intrinsic water-use efficiency and crop yield. *Functional Plant Biology* 31: 381–389.
- Sage, R.F. and Monson, R.K. (eds.) (1999). *C4 Plant Biology*. Academic Press.
- McDowell, N. et al. (2022). Plant responses to climate change. *Annual Review of Plant Biology* 73: 577–599.
- Asseng, S. et al. (2019). Rising temperatures reduce global wheat production. *Nature Climate Change* 5: 143–147.
