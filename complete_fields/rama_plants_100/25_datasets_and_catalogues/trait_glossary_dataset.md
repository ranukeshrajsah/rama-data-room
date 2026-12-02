---
title: Plant Trait Glossary Dataset
corpus_id: plants
domain: 25_datasets_and_catalogues
subdomain: traits
biological_scale: multi
document_type: glossary
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: standard botany, physiology, and ecology texts
corpus_path: complete_fields/rama_plants_100/25_datasets_and_catalogues/trait_glossary_dataset.md
---

# Plant Trait Glossary Dataset

This dataset defines key plant traits with definitions and units where applicable. Traits are organized by functional category; quantitative traits include measurement units. This glossary supports the knowledge graph's `TRAIT` entities and links to `24_knowledge_graph/schema.md`.

## Photosynthetic and physiological traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Photosynthetic pathway | C3, C4, or CAM carbon fixation strategy | Categorical (C3/C4/CAM/C3-C4 intermediate) | See `c4_photosynthesis_grasses.md`, `07_plant_physiology` |
| Maximum photosynthetic rate (Amax) | Light-saturated net CO₂ assimilation rate | µmol CO₂ m⁻² s⁻¹ | Varies with species, environment, measurement conditions |
| Stomatal conductance (gs) | Rate of water vapor loss through stomata | mol H₂O m⁻² s⁻¹ | Proxy for gas exchange; varies diurnally |
| Water use efficiency (WUE) | Carbon gained per water lost | µmol CO₂/mol H₂O or g C/kg H₂O | Instantaneous or intrinsic; varies by species and environment |
| Specific leaf area (SLA) | Leaf area per unit dry mass | cm²/g or m²/kg | Leaf economics spectrum; high SLA = fast turnover, low = conservative |
| Leaf dry matter content (LDMC) | Dry mass per unit fresh mass | g/g or % | Structural investment in leaves |
| Leaf nitrogen content (LNC) | Nitrogen per unit leaf area or mass | g N/m² or % N | Correlates with photosynthetic capacity |
| Chlorophyll content | Chlorophyll a+b per unit leaf area or mass | µg/cm² or mg/g | Proxy for photosynthetic apparatus size |
| Leaf lifespan | Time a leaf remains functional | months/years | Evergreen vs deciduous; affects carbon economics |
| Wood density | Dry mass per unit wood volume | g/cm³ | Varies by species; affects strength, decay resistance |
| Hydraulic conductivity | Water transport efficiency through xylem | kg m⁻¹ MPa⁻¹ s⁻¹ or mmol m⁻² s⁻¹ MPa⁻¹ | Varies by species, conduit size, vulnerability to cavitation |

## Reproductive and life-history traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Generation time | Time from seed to seed production | days/months/years | Annuals ~weeks-months; perennials years-decades |
| Mating system | Self-compatibility, outcrossing, apomixis | Categorical | Affects genetic diversity and evolution |
| Ploidy level | Number of chromosome sets | 2x, 4x, 6x, etc. | Polyploidy common in plants; see `polyploidy_wheat.md` |
| Genome size | Total DNA content per haploid nucleus | pg or Gb | Varies enormously; "C-value paradox" |
| Seed mass | Mass of a single seed | mg or g | Affects dispersal, establishment, dormancy |
| Seed dormancy | Delay of germination after dispersal | Categorical (physiological/physical/morphological/none) | See `seed_dormancy_nuts.md` |
| Germination rate | Proportion of seeds germinating under conditions | % or fraction | Affected by dormancy, environment, seed age |
| Reproductive output | Seeds or propagules per unit time/area | seeds/m²/year | Varies with resource availability, pollination |
| Flowering time | Time of year or days to flowering | days or seasonal timing | See `photoperiod_flowering_gene.md`, `vernalization_epigenetics.md` |
| Pollination syndrome | Flower traits matched to pollinator type | Categorical (bee/bird/bat/moth/fly/wind) | See `coevolution_pollinator_syndrome.md` |
| Dispersal syndrome | Seed/fruit traits matched to dispersal vector | Categorical (wind/animal/water/gravity) | See `wind_dispersal_dandelion.md` |

## Structural and morphological traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Growth form | Plant architecture category | Categorical (tree/shrub/herb/liana/epiphyte/etc.) | Affects resource acquisition and competition |
| Height | Maximum or typical plant height | m | Varies by species, environment, age |
| Leaf area index (LAI) | Leaf area per unit ground area | m²/m² or dimensionless | Canopy structure; affects light interception |
| Leaf shape | Leaf outline morphology | Categorical (simple/compound; shape types) | Affects light capture, heat dissipation |
| Leaf margin | Leaf edge characteristics | Categorical (entire/serrate/lobed/etc.) | Affects water loss, herbivory |
| Leaf thickness | Leaf blade thickness | mm | Correlates with sclerophylly, drought tolerance |
| Trichome density | Hair density on leaf/stem surfaces | per mm² | Affects water loss, UV protection, herbivory |
| Stomatal density | Stomata per unit leaf area | per mm² | Affects gas exchange, water use efficiency |
| Root:shoot ratio | Ratio of root biomass to shoot biomass | dimensionless | Affects nutrient/water acquisition vs growth |
| Specific root length | Root length per unit dry mass | m/g | Affects nutrient uptake efficiency |
| Mycorrhizal association | Type of fungal symbiosis | Categorical (AM/ECM/ericoid/none) | See `mycorrhiza_nutrient_uptake.md`, `orchid_mycorrhiza.md` |

## Stress tolerance and adaptation traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Drought tolerance | Ability to survive water deficit | Categorical (avoidance/tolerance/resistance) | Mechanisms vary; see `11_plant_adaptations/desert` |
| Cold tolerance | Ability to survive freezing | Categorical (freeze avoidance/tolerance) | Mechanisms: antifreeze proteins, osmolytes, membrane stabilization |
| Heat tolerance | Ability to survive high temperatures | Categorical | Mechanisms: heat shock proteins, membrane stability |
| Salt tolerance | Ability to tolerate soil/water salinity | Categorical (halophyte/glycophyte; mechanism types) | See `halophyte_salt_exclusion.md` |
| UV tolerance | Ability to tolerate high UV radiation | Categorical | Mechanisms: flavonoids, anthocyanins, thick cuticle |
| Flooding tolerance | Ability to survive waterlogging | Categorical (escape/tolerance) | Mechanisms: aerenchyma, anaerobic metabolism |
| Fire tolerance | Ability to survive fire | Categorical (resprouting/seed release/thick bark) | See `serotinous_cones_fire.md` |
| Heavy metal tolerance | Ability to tolerate toxic metal concentrations | Categorical (excluder/accumulator/hyperaccumulator) | Mechanisms: chelation, compartmentation, exclusion |
| Carnivory | Capture and digestion of prey for nutrients | Categorical (trap type: pitfall/glue/snap/tissue) | See carnivory records |
| Parasitism | Nutrient acquisition from host plants | Categorical (hemiparasite/holoparasite; root/stem) | See `parasitic_dodder.md`, `mistletoe_parasitism.md` |
| Mycoheterotrophy | Carbon acquisition from fungi | Categorical (full/partial mixotrophy) | See `orchid_mycorrhiza.md` |

## Chemical and defensive traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Secondary metabolite content | Concentration of defensive/signaling compounds | mg/g dry weight or % | Varies by compound class, tissue, environment |
| Alkaloid content | Nitrogen-containing secondary metabolites | mg/g or % | Many are toxic or pharmacologically active |
| Terpenoid content | Isoprene-based compounds | mg/g or % | Includes essential oils, resins, rubber |
| Phenolic content | Aromatic compounds (tannins, flavonoids, lignins) | mg/g or % | Antioxidant, defensive, structural roles |
| Cyanogenic potential | Capacity to release hydrogen cyanide | mg HCN/g or qualitative | Defense against herbivores; toxic if consumed |
| Glucosinolate content | Mustard oil glucosides (Brassicaceae) | µmol/g or mg/g | Defense; hydrolyzed to isothiocyanates |
| Tannin content | Polyphenolic compounds | % or mg/g | Defense, digestibility reduction, wine/tea quality |
| Latex production | Milky exudate from laticifers | Presence/absence; composition varies | Defense, wound sealing, some have medicinal uses |
| Resin production | Sticky terpenoid exudate | Presence/absence; composition varies | Defense against insects/pathogens, wound sealing |
| Essential oil content | Volatile aromatic compounds | % or mg/g | Flavor, fragrance, defense, medicinal uses |

## Nutritional and food quality traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Protein content | Protein concentration in edible tissue | % dry weight or fresh weight | Varies by crop, tissue, processing |
| Starch content | Starch concentration in storage organs | % dry weight | Major energy storage; varies by crop |
| Oil content | Lipid concentration in seeds/fruits | % dry weight | Varies by species, cultivar, tissue |
| Fiber content | Structural carbohydrates (cellulose, hemicellulose) | % dry weight | Affects digestibility, texture, industrial uses |
| Sugar content | Soluble carbohydrates | % or °Brix | Affects sweetness, fermentation, processing |
| Vitamin content | Ascorbic acid, B vitamins, etc. | mg/100g or % DV | Varies by species, cultivar, growing conditions |
| Mineral content | Macro- and micronutrients | mg/100g or ppm | Affects nutritional quality |
| Anti-nutritional factors | Compounds reducing nutrient availability or toxicity | mg/g or qualitative | Phytates, oxalates, protease inhibitors, lectins |

## Ecological and community traits

| Trait | Definition | Unit / Type | Notes |
|---|---|---|---|
| Specific leaf area (SLA) | Leaf area per unit dry mass | cm²/g or m²/kg | Leaf economics spectrum (see above) |
| Leaf nitrogen content (LNC) | Nitrogen per unit leaf area or mass | g N/m² or % N | Correlates with photosynthetic capacity |
| Wood density | Dry mass per unit wood volume | g/cm³ | Affects decomposition, fire resistance |
| Specific root length | Root length per unit dry mass | m/g | Affects nutrient uptake efficiency |
| Plant height | Maximum or typical height | m | Affects light competition, dispersal |
| Crown shape | Canopy architecture | Categorical | Affects light interception, wind resistance |
| Phenology | Timing of life cycle events | Seasonal timing or days | See flowering time traits |
| Serotiny | Seed retention until fire or other disturbance | Categorical (serotinous/non-serotinous) | See `serotinous_cones_fire.md` |
| Masting | Synchronized irregular seed production | Categorical (masting/non-masting) | Bet-hedging against predators |

## Measurement and methodology notes

1. **Standardization.** Trait measurements should specify tissue (leaf, stem, root, seed), developmental stage, growing conditions, and measurement method.
2. **Environmental variation.** Many traits vary with environment (light, water, nutrients, temperature); controlled conditions are needed for comparable measurements.
3. **Units matter.** Always record units (e.g., SLA in cm²/g vs m²/kg); conversions are straightforward but errors are common.
4. **Trait databases.** TRY Plant Trait Database, LEDA, and similar databases provide standardized trait data for many species.
5. **Functional traits vs. taxonomic traits.** This glossary focuses on functional traits relevant to ecology, evolution, and agriculture; taxonomic characters are in morphology documents.

## References

- Cornelissen, J.H.C. et al. 2003. A handbook of protocols for standardised and easy measurement of plant functional traits. *Australian Journal of Botany* 51:335–380.
- Kattge, J. et al. 2011. TRY – a global database of plant traits. *Global Change Biology* 17:2905–2935.
- Westoby, M. et al. 2002. Plant ecological strategies: three axes of specialisation. *New Phytologist* 155:233–244. (Leaf economics spectrum.)
- Díaz, S. et al. 2016. The global spectrum of plant form and function. *Nature* 529:167–171. (Global plant trait database.)
- Reich, P.B. 2014. The world-wide fast–slow plant economics spectrum: a traits manifesto. *Journal of Ecology* 102:275–301.
