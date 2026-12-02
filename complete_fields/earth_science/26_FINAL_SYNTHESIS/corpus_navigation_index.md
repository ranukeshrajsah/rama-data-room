---
id: ES-NAV-INDEX-001
title: "Corpus Navigation Index — Master Navigational Guide to north/earth_science"
department: "26_FINAL_SYNTHESIS"
subject: "How to find and use every part of the Earth Sciences knowledge corpus"
authoring_agent: "AG-TP3"
date: "2026-11-25"
status: "completed"
evidence_notes: "Descriptive index only; counts verified against the corpus tree and 25_QUALITY_ASSURANCE/coverage_audit.md on 2026-11-25."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/26_FINAL_SYNTHESIS/corpus_navigation_index.md
document_type: index
last_reviewed: 2026-11-25
---

# Corpus Navigation Index — Master Navigational Guide

This index is the map of the `north/earth_science/` corpus: ~780,000 words of
markdown treatises, five case-study collections, 17 structured JSONL
reference databases, a 1,183-entity knowledge graph, and four synthesis
volumes. Use it to find the right file for a question, to audit coverage,
or to extend the corpus. Section numbers below refer to the corpus's own
directory numbering (`00_MASTER_CONTROL/` … `26_FINAL_SYNTHESIS/`).

---






## 1. Navigating by Department

The corpus is organized around **33 departments** defined in
`00_MASTER_CONTROL/master_taxonomy.md`, realized as 27 top-level
directories (`01_`–`26_`, skipping none). The mapping below lists each
department's canonical path(s) and its principal treatise file(s) with a
one-line description. File counts per top-level directory appear in
parentheses.

### Control and synthesis layers

| Dept | Path | Contents |
|---|---|---|
| — | `00_MASTER_CONTROL/` | Mission, taxonomy, agent assignments, execution log, progress register CSV, corpus manifest JSON, unresolved tasks. Start here for provenance. |
| 33 | `22_RESEARCH_FRONTIERS/` (4 files) | `open_questions_and_frontiers.md`; `active_debates/scientific_debates_register.md` (7,159 words — the corpus's main "active debate" register); `emerging_technologies/emerging_technologies_earth_science.md`; `future_research/research_frontiers_2050_2100.md`. |
| — | `23_KNOWLEDGE_GRAPH/` (2 JSONL + ontology + metadata + expansion plan) | Machine-readable entities/relationships; see §7. |
| — | `24_BIBLIOGRAPHY/foundational_books/foundational_bibliography.md` | Single 9k-word curated bibliography of real, verifiable works. |
| — | `25_QUALITY_ASSURANCE/coverage_audit.md` | The one executed QA audit (2026-11-25): file/JSONL counts, header compliance, overlap notes. |
| — | `26_FINAL_SYNTHESIS/` (4 files) | `complete_earth_science_synthesis.md` (12-part integrated volume), `interdisciplinary_connections.md` (15 named bridges), `master_glossary.md` (~5.7k words), `final_corpus_report.md` (coverage/gap analysis). See §8. |

### The 33 departments → treatise files

1. **Foundations of Earth Sciences** — `01_FOUNDATIONS/` (15 files, ~64k words).
   `foundations_of_earth_science.md` and `earth_system_science.md` are the
   two anchor treatises; `scientific_methods_and_reasoning.md` covers
   method; `laws_and_theories/` holds four files on geological principles,
   physical/chemical laws, process laws, and theories/frameworks;
   `earth_system_cycles/` covers carbon, water, sediment, N/P/S, and
   tectonics–climate–biosphere coupling; `societal_earth_sciences/` covers
   human–environment interactions and geoheritage/ethics/policy.
2. **Physical Geology** — `02_GEOLOGY/physical_geology/`:
   `rocks_minerals_field_guide.md` (field-oriented rock/mineral survey) and
   `volcanology_deep/volcanology_physical.md`; siblings in `02_GEOLOGY/`:
   `mineralogy/minerals_and_mineral_formation.md`,
   `petrology/igneous_sedimentary_metamorphic_petrology.md`.
3. **Structural Geology & Tectonics** — `02_GEOLOGY/structural_geology/stress_strain_and_deformation.md`
   (stress, strain, faults, folds) and `02_GEOLOGY/tectonics/plate_tectonics_and_geodynamics.md`
   (the corpus's central tectonic treatise).
4. **Historical Geology & Stratigraphy** —
   `02_GEOLOGY/historical_geology/earth_history.md` and
   `02_GEOLOGY/stratigraphy/principles_of_stratigraphy_and_dating.md`
   (relative/absolute dating, sequence stratigraphy).
5. **Geophysics** — `03_GEOPHYSICS/` (6 files):
   `geophysical_methods/geophysical_methods_and_inversion.md`,
   `gravity/gravimetry_and_isostasy.md`,
   `seismology/seismology_and_seismic_waves.md`.
6. **Earth's Interior & Deep Earth** — `03_GEOPHYSICS/deep_earth/earths_interior.md`
   (layered Earth, composition, temperature, core formation).
7. **Geochemistry & Isotope Science** — `04_GEOCHEMISTRY/` (3 files):
   `elemental_geochemistry/`, `isotope_geochemistry/` (stable + radiogenic
   systems, dating), `aqueous_geochemistry/aqueous_and_environmental_geochemistry.md`.
8. **Mineral Resources & Economic Geology** —
   `02_GEOLOGY/economic_geology/ore_deposits_and_mineral_systems.md` plus
   `15_RESOURCES_AND_APPLIED_GEOSCIENCE/mineral_resources/critical_minerals_and_supply_chains.md`.
9. **Volcanology & Geothermal Science** — the physical volcanology treatise
   at `02_GEOLOGY/physical_geology/volcanology_deep/volcanology_physical.md`
   (see dept 2); hazards side in `13_NATURAL_HAZARDS/volcanoes/volcanic_hazards.md`.
10. **Seismology, Earthquakes & Geodynamic Hazards** —
    `03_GEOPHYSICS/seismology/earthquakes.md` and
    `13_NATURAL_HAZARDS/` earthquake-related material.
11. **Geomorphology & Landscape Science** — `05_GEOMORPHOLOGY/` (3 files,
    ~15k words): `fluvial/fluvial_geomorphology.md`,
    `glacial_coastal_aeolian/glacial_coastal_aeolian_geomorphology.md`,
    `tectonic_hillslope_karst/hillslope_tectonic_karst_geomorphology.md`.
    (Merged-topic files — each covers several subfields.)
12. **Hydrology & Water Science** — `06_HYDROLOGY/` (4 files):
    `surface_water/watershed_and_river_hydrology.md`,
    `groundwater/groundwater_hydrology_and_aquifers.md`,
    `karst_hydrogeology/karst_hydrogeology.md`,
    `hydrogeochemistry/water_quality_contamination_and_models.md`.
13. **Oceanography & Marine Science** — `07_OCEANOGRAPHY/` (6 files):
    `physical/physical_oceanography.md`, `chemical_biological/` (combined
    marine geochemistry/ecosystems treatise), `deep_ocean/deep_ocean_science.md`,
    plus coastal files (`coastal/coastal_oceanography.md`,
    `coastal/coastal_marine_geology_deep.md`, `geological/coastal_marine_geology.md` —
    flagged overlap, see §10 caveats).
14. **Atmospheric Science & Meteorology** —
    `08_ATMOSPHERE_AND_CLIMATE/atmospheric_science/atmospheric_science_and_meteorology.md`
    and `meteorology/boundary_layer_and_mountain_meteorology.md`.
15. **Climate Science & Paleoclimate** —
    `08_ATMOSPHERE_AND_CLIMATE/climate_science/climate_science.md` and
    `paleoclimate/paleoclimate_science.md` (proxy records, past climates).
16. **Cryosphere & Glaciology** — `09_CRYOSPHERE/` (3 files):
    `glaciology/glaciology_and_ice_sheets.md`,
    `ice_core_science/ice_core_science.md`,
    `polar_regions/arctic_and_antarctic_earth_systems.md`.
17. **Soil Science & Pedology** —
    `10_SOIL_AND_BIOGEOCHEMISTRY/pedology/soil_science_and_pedology.md`
    (thinnest department, ~10k words total with dept 18).
18. **Biogeochemistry & Earth's Living Systems** —
    `10_SOIL_AND_BIOGEOCHEMISTRY/biogeochemical_cycles/biogeochemistry_and_element_cycles.md`;
    carbon-cycle depth also in `01_FOUNDATIONS/earth_system_cycles/carbon_cycle.md`.
19. **Paleontology & Evolutionary Earth Science** — `11_PALEONTOLOGY/`
    (8 files, ~45k words): `taphonomy_and_fossilization.md`,
    `diversity_and_evolutionary_patterns.md`, `mass_extinctions.md`,
    `paleoecology_and_evolutionary_paleobiology.md`,
    `micropaleontology_and_paleobotany.md`, `ichnology.md`,
    `vertebrate_paleontology.md` (under `invertebrate/` dir — naming
    quirk), `paleoanthropology_interfaces.md`.
20. **Environmental Earth Science** —
    `12_ENVIRONMENTAL_EARTH_SCIENCE/environmental_geology.md`,
    `contaminant_transport/contaminant_transport_and_remediation_deep.md`,
    `monitoring_remediation/environmental_monitoring_and_remediation.md`.
21. **Natural Hazards & Disaster Science** — `13_NATURAL_HAZARDS/` (4 files):
    `landslides/landslide_science.md`, `tsunamis/tsunami_science.md`,
    `volcanoes/volcanic_hazards.md`,
    `compound_hazards/floods_landslides_compound_hazards.md`.
22. **Geodesy, Cartography & Geospatial Science** —
    `14_GEODESY_AND_GEOSPATIAL/` (6 files):
    `geodesy/geodesy_and_reference_frames.md`,
    `inSAR_in_geoscience/insar_and_space_geodesy.md`,
    `remote_sensing/remote_sensing_deep.md` +
    `remote_sensing/gis_and_remote_sensing.md`,
    `gis/gis_applications_earth_science.md`,
    `geostatistics_spatial/geostatistics_and_spatial_analysis.md`.
    (Note: `gis/` and `gis_remote_sensing/` overlap is documented in the
    coverage audit; only `gis/` survives as a populated dir.)
23. **Exploration & Applied Geosciences** —
    `15_RESOURCES_AND_APPLIED_GEOSCIENCE/` (6 files):
    `petroleum_systems/petroleum_systems_deep.md`,
    `energy_geology/fossil_fuels_and_energy_geology.md`,
    `mining_geology/geometallurgy_and_mining_geology.md`,
    `energy_transition/energy_transition_geoscience.md`,
    `geological_hydrogen/geological_hydrogen.md`, plus critical minerals
    (dept 8).
24. **Engineering Geology & Geotechnical Earth Science** —
    `02_GEOLOGY/engineering_geology/engineering_geology.md` and
    `geotechnical_deep/tunnels_dams_foundations.md`.
25. **Coastal, Estuarine & Marine Geology** — the coastal treatises under
    `07_OCEANOGRAPHY/coastal/` and `07_OCEANOGRAPHY/geological/` (dept 13).
26. **Polar & High-Mountain Earth Science** —
    `09_CRYOSPHERE/polar_regions/arctic_and_antarctic_earth_systems.md`
    plus `18_REGIONAL_EARTH_SCIENCE/himalaya/himalayan_earth_science.md`.
27. **Earth's Origin & Planetary Science Interfaces** —
    `17_PLANETARY_AND_EARLY_EARTH/` (2 files, ~10.5k words):
    `earth_origin_early_earth.md` and
    `planetary_geology/planetary_geology.md` (comparative planetology).
28. **Natural Resources, Energy & Sustainability** —
    `15_RESOURCES_AND_APPLIED_GEOSCIENCE/` energy files (dept 23).
29. **Earth Science Methods, Instruments & Experimentation** —
    `19_METHODS_AND_INSTRUMENTS/` (24 files); see §6.
30. **Computational, Mathematical & Quantitative Earth Science** —
    `16_MATHEMATICS_AND_COMPUTATION/` (6 files):
    `mathematical_foundations/mathematical_foundations.md` (the Part V
    cross-cutting volume), `earth_system_models/earth_system_models.md`,
    `machine_learning/ml_in_earth_science.md` +
    `machine_learning/physics_informed_ml.md`,
    `geostatistics/geostatistics_and_spatial_statistics.md`,
    `scientific_computing/high_performance_computing.md`.
31. **Human, Historical & Societal Earth Sciences** —
    `01_FOUNDATIONS/societal_earth_sciences/` (2 files) plus the 49 country
    profiles in `18_REGIONAL_EARTH_SCIENCE/country_profiles/`.
32. **Regional & Global Earth Science** — `18_REGIONAL_EARTH_SCIENCE/`
    (59 files, ~131k words, the largest directory); see §5.
33. **Emerging & Frontier Earth Sciences** — `22_RESEARCH_FRONTIERS/`
    (dept 33 above).

### Complete treatise file inventory

For agents that need file-level granularity, every content `.md` file in
the corpus (excluding `00_MASTER_CONTROL/` and this directory) is listed
below by directory. Descriptions are one line each; word counts are
approximate.

**`01_FOUNDATIONS/`** — `foundations_of_earth_science.md` (discipline
scope, Earth-system framing); `earth_system_science.md` (coupled-systems
treatise); `scientific_methods_and_reasoning.md` (hypothesis testing,
field vs lab vs model evidence); `earth_system_cycles/carbon_cycle.md`;
`earth_system_cycles/water_cycle.md`;
`earth_system_cycles/nitrogen_phosphorus_sulfur_cycles.md`;
`earth_system_cycles/sediment_cycle_and_landscape_systems.md`;
`earth_system_cycles/tectonics_climate_biosphere_human.md`;
`earth_system_cycles/earths_energy_budget_and_climate_engine.md`;
`laws_and_theories/earth_process_laws.md`;
`laws_and_theories/geological_principles_and_laws.md`;
`laws_and_theories/physical_chemical_laws.md`;
`laws_and_theories/theories_and_frameworks.md`;
`societal_earth_sciences/human_environment_interactions.md`;
`societal_earth_sciences/geoheritage_policy_ethics.md`.

**`02_GEOLOGY/`** — `physical_geology/rocks_minerals_field_guide.md`;
`physical_geology/volcanology_deep/volcanology_physical.md`;
`mineralogy/minerals_and_mineral_formation.md`;
`petrology/igneous_sedimentary_metamorphic_petrology.md`;
`sedimentology/sedimentology.md`;
`stratigraphy/principles_of_stratigraphy_and_dating.md`;
`structural_geology/stress_strain_and_deformation.md`;
`tectonics/plate_tectonics_and_geodynamics.md`;
`historical_geology/earth_history.md`;
`economic_geology/ore_deposits_and_mineral_systems.md`;
`engineering_geology/engineering_geology.md`;
`engineering_geology/geotechnical_deep/tunnels_dams_foundations.md`.

**`03_GEOPHYSICS/`** — `seismology/seismology_and_seismic_waves.md`;
`seismology/earthquakes.md`; `deep_earth/earths_interior.md`;
`geomagnetism/geomagnetism_and_paleomagnetism.md`;
`gravity/gravimetry_and_isostasy.md`;
`geophysical_methods/geophysical_methods_and_inversion.md`.

**`04_GEOCHEMISTRY/`** — `elemental_geochemistry/elemental_geochemistry.md`;
`isotope_geochemistry/isotope_geochemistry.md`;
`aqueous_geochemistry/aqueous_and_environmental_geochemistry.md`.

**`05_GEOMORPHOLOGY/`** — `fluvial/fluvial_geomorphology.md`;
`glacial_coastal_aeolian/glacial_coastal_aeolian_geomorphology.md`;
`tectonic_hillslope_karst/hillslope_tectonic_karst_geomorphology.md`.

**`06_HYDROLOGY/`** — `surface_water/watershed_and_river_hydrology.md`;
`groundwater/groundwater_hydrology_and_aquifers.md`;
`karst_hydrogeology/karst_hydrogeology.md`;
`hydrogeochemistry/water_quality_contamination_and_models.md`.

**`07_OCEANOGRAPHY/`** — `physical/physical_oceanography.md`;
`chemical_biological/marine_geochemistry_and_ecosystems.md`;
`deep_ocean/deep_ocean_science.md`; `coastal/coastal_oceanography.md`;
`coastal/coastal_marine_geology_deep.md`;
`geological/coastal_marine_geology.md`.

**`08_ATMOSPHERE_AND_CLIMATE/`** —
`atmospheric_science/atmospheric_science_and_meteorology.md`;
`meteorology/boundary_layer_and_mountain_meteorology.md`;
`atmospheric_chemistry/atmospheric_chemistry_deep.md`;
`climate_science/climate_science.md`;
`paleoclimate/paleoclimate_science.md`.

**`09_CRYOSPHERE/`** — `glaciology/glaciology_and_ice_sheets.md`;
`ice_core_science/ice_core_science.md`;
`polar_regions/arctic_and_antarctic_earth_systems.md`.

**`10_SOIL_AND_BIOGEOCHEMISTRY/`** —
`pedology/soil_science_and_pedology.md`;
`biogeochemical_cycles/biogeochemistry_and_element_cycles.md`.

**`11_PALEONTOLOGY/`** — `taphonomy/taphonomy_and_fossilization.md`;
`diversity_through_time/diversity_and_evolutionary_patterns.md`;
`mass_extinctions/mass_extinctions.md`;
`paleoecology_evolution/paleoecology_and_evolutionary_paleobiology.md`;
`micropaleontology_paleobotany/micropaleontology_and_paleobotany.md`;
`ichnology/ichnology.md`; `invertebrate/vertebrate_paleontology.md`;
`human_evolution/paleoanthropology_interfaces.md`.

**`12_ENVIRONMENTAL_EARTH_SCIENCE/`** — `environmental_geology.md`;
`contaminant_transport/contaminant_transport_and_remediation_deep.md`;
`monitoring_remediation/environmental_monitoring_and_remediation.md`.

**`13_NATURAL_HAZARDS/`** —
`landslides/landslide_science.md`; `tsunamis/tsunami_science.md`;
`volcanoes/volcanic_hazards.md`;
`compound_hazards/floods_landslides_compound_hazards.md`.

**`14_GEODESY_AND_GEOSPATIAL/`** —
`geodesy/geodesy_and_reference_frames.md`;
`inSAR_in_geoscience/insar_and_space_geodesy.md`;
`remote_sensing/remote_sensing_deep.md`;
`remote_sensing/gis_and_remote_sensing.md`;
`gis/gis_applications_earth_science.md`;
`geostatistics_spatial/geostatistics_and_spatial_analysis.md`.

**`15_RESOURCES_AND_APPLIED_GEOSCIENCE/`** —
`petroleum_systems/petroleum_systems_deep.md`;
`energy_geology/fossil_fuels_and_energy_geology.md`;
`mining_geology/geometallurgy_and_mining_geology.md`;
`energy_transition/energy_transition_geoscience.md`;
`geological_hydrogen/geological_hydrogen.md`;
`mineral_resources/critical_minerals_and_supply_chains.md`.

**`16_MATHEMATICS_AND_COMPUTATION/`** —
`mathematical_foundations/mathematical_foundations.md`;
`earth_system_models/earth_system_models.md`;
`machine_learning/ml_in_earth_science.md`;
`machine_learning/physics_informed_ml.md`;
`geostatistics/geostatistics_and_spatial_statistics.md`;
`scientific_computing/high_performance_computing.md`.

**`17_PLANETARY_AND_EARLY_EARTH/`** —
`earth_origin_early_earth.md`; `planetary_geology/planetary_geology.md`.

**`18_REGIONAL_EARTH_SCIENCE/`** — 59 files; see §5 for the full breakdown
(49 country profiles + basins/provinces/continents/focused regions).

**`19_METHODS_AND_INSTRUMENTS/`** — 24 files; see §6.

**`20_REFERENCE_DATABASES/`** — 17 JSONL DBs + 4 Markdown supplements +
README; see §3.

**`21_CASE_STUDIES/`** — 5 files / 85 cases; see §4.

**`22_RESEARCH_FRONTIERS/`** — 4 files; see §1 control table.

**`24_BIBLIOGRAPHY/`** — `foundational_books/foundational_bibliography.md`.

---

## 2. Navigating by Question Type

"I want to understand X" → start here:

| Question type | Start with | Then |
|---|---|---|
| How does the whole Earth system fit together? | `01_FOUNDATIONS/earth_system_science.md`, `26_FINAL_SYNTHESIS/complete_earth_science_synthesis.md` | `interdisciplinary_connections.md` (15 bridges) |
| Plate tectonics / why mountains, oceans, volcanoes exist | `02_GEOLOGY/tectonics/plate_tectonics_and_geodynamics.md` | `03_GEOPHYSICS/deep_earth/earths_interior.md`, synthesis Part III |
| A specific rock/mineral/element | `20_REFERENCE_DATABASES/*.jsonl` (minerals, rocks, elements); `02_GEOLOGY/mineralogy/`, `petrology/` | `23_KNOWLEDGE_GRAPH/entities.jsonl` |
| Earthquakes, tsunami, volcanic, flood, landslide risk | `03_GEOPHYSICS/seismology/`, `13_NATURAL_HAZARDS/` | `21_CASE_STUDIES/natural_disasters/disaster_case_studies.md` |
| Groundwater, rivers, water quality, karst | `06_HYDROLOGY/` (4 files) | `20_REFERENCE_DATABASES/aquifers.jsonl`, `rivers.jsonl`; KG `OCCURS_IN` queries |
| Ocean circulation, marine chemistry, coasts | `07_OCEANOGRAPHY/physical/`, `chemical_biological/`, `coastal/` | `ocean_currents.jsonl`; `18_REGIONAL_EARTH_SCIENCE/ocean_basins/` |
| Climate change, past climates, paleoclimate proxies | `08_ATMOSPHERE_AND_CLIMATE/climate_science/`, `paleoclimate/` | `01_FOUNDATIONS/earth_system_cycles/carbon_cycle.md`; `ice_core_science.md` |
| Glaciers, ice sheets, polar regions | `09_CRYOSPHERE/` | `glaciers.jsonl`; `21_CASE_STUDIES/geological_events/` (Snowball Earth, Younger Dryas) |
| Fossils, mass extinctions, human evolution | `11_PALEONTOLOGY/` (8 files) | `21_CASE_STUDIES/geological_events/` + `scientific_discoveries/` |
| Pollution, contamination, remediation | `12_ENVIRONMENTAL_EARTH_SCIENCE/` | `04_GEOCHEMISTRY/aqueous_geochemistry/`; `hydrogeochemistry/` |
| Oil, gas, minerals, mining, hydrogen, critical minerals | `15_RESOURCES_AND_APPLIED_GEOSCIENCE/` (6 files) | `02_GEOLOGY/economic_geology/`; `21_CASE_STUDIES/resource_discoveries/` |
| How do we measure/map/model the Earth? | `19_METHODS_AND_INSTRUMENTS/` protocols; `14_GEODESY_AND_GEOSPATIAL/`; `16_MATHEMATICS_AND_COMPUTATION/` | `instruments.jsonl`, `models.jsonl`, `equations.jsonl` |
| A specific country/region/basin | `18_REGIONAL_EARTH_SCIENCE/country_profiles/` (49), `basins/`, `provinces/` | KG `location` entities |
| Famous events/discoveries as worked examples | `21_CASE_STUDIES/` (85 cases in 5 files) | Each case has 12 numbered sections |
| What's still debated or unknown? | `22_RESEARCH_FRONTIERS/` (4 files) | KG entities with `verification_status: debated` |
| Definitions/jargon | `26_FINAL_SYNTHESIS/master_glossary.md` | Treatise glossaries inline |
| Citations/further reading | `24_BIBLIOGRAPHY/foundational_books/foundational_bibliography.md` | Per-file reference sections |

---

## 3. Reference Databases Quick Index

`20_REFERENCE_DATABASES/` — flat JSONL files (one JSON object per line;
machine-readable starter sets, **not exhaustive**) plus four Markdown
supplements. Every record carries `id`, `name`, `category`, `source`,
`verification_status` (`verified`/`unverified`). Total: **472 JSONL
entries** + supplements.

| File | Contents | Entries |
|---|---|---|
| `minerals.jsonl` | Mineral species w/ formula, hardness, system | 96 |
| `rocks.jsonl` | Rock types w/ texture, environment | 50 |
| `elements_and_isotopes.jsonl` | Elements, REE, stable/radiogenic isotopes | 63 |
| `tectonic_plates.jsonl` | Plates and boundary types | 19 |
| `faults.jsonl` | Notable faults | 10 |
| `volcanoes.jsonl` | Notable volcanoes | 20 |
| `earthquakes.jsonl` | Major historical earthquakes | 20 |
| `rivers.jsonl` | Major river systems | 16 |
| `aquifers.jsonl` | Major aquifers | 11 |
| `glaciers.jsonl` | Major ice masses | 16 |
| `soils.jsonl` | USDA + WRB soil groups | 40 |
| `ocean_currents.jsonl` | Major currents | 16 |
| `climate_indices.jsonl` | ENSO, NAO, AMO, PDO, IOD, MJO, AO, SAM… | 12 |
| `equations.jsonl` | Governing equations | 20 |
| `instruments.jsonl` | Field/lab instruments | 24 |
| `models.jsonl` | Earth system models | 18 |
| `datasets.jsonl` | EO datasets/missions | 21 |

Markdown supplements (curated lists, not JSONL):
`formations/geological_formations.md` (~6.2k words, named stratigraphic
formations), `minerals_extended/minerals_expanded.md` (~14.7k words,
expanded species incl. Appendix B of uncertain/unverified entries),
`time_scale/geological_time_scale.md` (~6.3k words, chronostratigraphic
scale), `hazards/hazard_database_supplement.md` (~4.4k words).
`README.md` documents the schema and optional per-domain fields.

---

## 4. Case Studies Index

`21_CASE_STUDIES/` — **5 collections, 85 case studies total**, each
following a 12-section structure (background, setting, timeline,
mechanism, evidence, investigation, quantitative findings,
consequences, interpretations, uncertainties, lessons, references).

| File | Cases | Scope |
|---|---|---|
| `geological_events/case_studies_earth_history.md` | 14 | Deep-time events: Chicxulub, end-Permian extinction, Snowball Earth ×2, Great Oxidation Event, Ordovician glaciation, PETM, Deccan Traps, Ontong Java LIP, Messinian salinity crisis, Younger Dryas, Toarcian OAE, Anthropocene markers, Late Devonian extinction, 8.2 ka event |
| `natural_disasters/disaster_case_studies.md` | 14 | Instrumental-era disasters: Valdivia 1960, Sumatra 2004, Tōhoku 2011, Nepal Gorkha 2015, St. Helens 1980, Pinatubo 1991, Tambora 1815, Krakatoa 1883, Haiti 2010, Chile 2010, Wenchuan 2008, Joplin 2011, Derna 2023, Freetown 2017 |
| `scientific_discoveries/scientific_discovery_case_studies.md` | 19 | Discovery history: continental drift → plate tectonics synthesis, magnetic stripes, deep-Earth/core structure, radioactive dating, X-ray crystallography, Benioff zones, ice ages, Alvarez impact theory, Snowball Earth, Cambrian explosion, Hadean zircons, earliest life, giant impact, deep carbon cycle, Critical Zone Observatories |
| `resource_discoveries/resource_discovery_case_studies.md` | 18 | Ore/energy finds: Witwatersrand, Kalgoorlie, Carajás, Escondida, Grasberg, Oyu Tolgoi, Mount Weld, Bayan Obo, Ekati, Argyle, North Sea, Prudhoe Bay, Ghawar, Marcellus, Vaca Muerta, S. China Sea, Guyana–Suriname, Santos pre-salt |
| `environmental_incidents/environmental_incident_case_studies.md` | 20 | Pollution/industrial: Minamata, itai-itai, Love Canal, Times Beach, Bhopal, Chernobyl, Fukushima, Deepwater Horizon, Exxon Valdez, Three Mile Island, Teton & Banqiao dam failures, Brumadinho, Samarco, Mount Polley, Baia Mare, Ok Tedi, Panguna, Niger Delta, oil sands tailings |

---

## 5. Regional Index

`18_REGIONAL_EARTH_SCIENCE/` — 59 files, ~131k words (largest directory).

- **Continents** (1 file): `continents/continental_earth_science.md` —
  comparative treatment of continental crust, cratons, orogens.
- **Basins** (3): `basins/amazon_basin.md`, `basins/congo_basin.md`,
  `basins/sahara_africa.md`.
- **Provinces** (3): `provinces/andes.md`, `provinces/east_african_rift.md`,
  `provinces/alpine_himalayan_comparison.md`.
- **Focused regions** (2): `himalaya/himalayan_earth_science.md`,
  `nepal/nepal_earth_science.md`.
- **Ocean basins** (1):
  `ocean_basins/ocean_basins_and_marine_regions.md`.
- **Country profiles** (49, one `.md` each in `country_profiles/`):
  Afghanistan, Argentina, Australia, Austria, Belgium, Bolivia, Brazil,
  Canada, Chile, China, Colombia, Democratic Republic of the Congo,
  Ecuador, Egypt, Ethiopia, France, Germany, Ghana, India, Indonesia,
  Iran, Iraq, Italy, Japan, Kazakhstan, Kenya, Malaysia, Morocco,
  Netherlands, New Zealand, Nigeria, Pakistan, Paraguay, Peru,
  Philippines, Portugal, Russia, Saudi Arabia, South Africa, Spain,
  Switzerland, Thailand, Turkey, United Kingdom, United States, Uruguay,
  Uzbekistan, Venezuela, Vietnam. Each profile covers the country's
  geology, tectonic setting, resources, hazards, and climate context.

Caveat: the spec envisioned continent-per-file regional volumes and ~195
country profiles; current coverage is a first-pass subset (49 countries,
single continent file) — flagged in `final_corpus_report.md` §6.

---

## 6. Methods Index

`19_METHODS_AND_INSTRUMENTS/` — 24 files: 20 numbered protocols + 4
methods treatises.

**Protocols** (`protocols/`, numbered 01–20):
01 geological field mapping · 02 core logging · 03 thin-section
petrography · 04 X-ray diffraction · 05 XRF/EPMA · 06 ICP-MS · 07 U–Pb
zircon geochronology · 08 Ar–Ar geochronology · 09 luminescence dating ·
10 cosmogenic nuclide dating · 11 C-14 dating · 12 stable isotope analysis
· 13 seismic refraction survey · 14 electrical resistivity survey · 15
ground-penetrating radar · 16 gravity/magnetic surveys · 17 GNSS crustal
monitoring · 18 InSAR processing · 19 water sampling/hydrochemistry ·
20 soil sampling/analysis.

**Treatises**: `field_methods/field_and_lab_methods.md`,
`geophysical_surveys/seismic_reflection_seismology.md`,
`laboratory/laboratory_analytical_methods.md`,
`remote_sensing/multispectral_hyperspectral_remote_sensing.md`.

Related quantitative-methods depth lives in
`16_MATHEMATICS_AND_COMPUTATION/` and geospatial depth in
`14_GEODESY_AND_GEOSPATIAL/`; instrument records in
`20_REFERENCE_DATABASES/instruments.jsonl` (24 entries).

---

## 7. Knowledge Graph Usage Guide

`23_KNOWLEDGE_GRAPH/` — ESKG v1.0.0 (AG-22, 2026-11-24):
`entities.jsonl` (**1,183 records**), `relationships.jsonl` (**1,670
records**), `ontology.json` (type/predicate definitions),
`graph_metadata.json` (counts, distributions),
`graph_expansion/graph_expansion_plan.md` (~5k words; staged plan to
~10k entities, three supply sources: DB import, treatise mining,
programmatic generation).

**Entity schema** (one JSON object per line):
`{"id","type","name","attributes":{…},"provenance","confidence","verification_status"}`.
Types: discipline (41), concept (531), process (130), location (107),
mineral (83), element (76), rock (67), isotope (37), instrument (47),
hazard (21), equation (16), model (14), theory (13). Entity
`verification_status`: established (1170), accepted (7), debated (5),
unverified (1). Confidence: high (1178), medium (5).

**Relationship schema**: `{"subject","predicate","object","provenance","confidence"}`
— subject/object are entity IDs (short slugs like `geology`, `quartz`).
Confidence: high 1326 / medium 318 / low 26.

**Predicate vocabulary** (19 predicates, defined in `ontology.json`):
`IS_A`, `PART_OF`, `COMPOSED_OF` (420), `FORMED_BY` (120), `CAUSED_BY`
(31), `INFLUENCES` (169), `INTERACTS_WITH`, `MEASURED_BY` (77),
`MODELED_BY` (19), `OCCURS_IN` (236), `ASSOCIATED_WITH` (67),
`PRECEDES` (40), `FOLLOWS` (1), `DERIVED_FROM` (12), `EVIDENCED_BY`
(16), `EXPLAINS` (43), `REQUIRES` (27), `APPLIED_IN` (180), `AFFECTS` (46),
`TRANSFORMS_INTO` (18).

**How to query** (JSONL = line-grep / stream-parse friendly):
- All minerals: `grep '"type":"mineral"' entities.jsonl`
- Everything quartz relates to:
  `grep '"subject":"quartz"\|"object":"quartz"' relationships.jsonl`
- What forms X / what X is made of: filter `predicate` `FORMED_BY` /
  `COMPOSED_OF`.
- Confidence-filtered queries: keep only `"confidence":"high"` for
  load-bearing claims; inspect `debated`/`low` for frontier material.
- Cross-walk to DBs: KG uses short slugs (`mineral` type, e.g. `quartz`),
  DBs use prefixed slugs (`min_quartz`) — a mapping pass is a known gap
  (see `final_corpus_report.md` §5.3.6).

**Worked example.** To answer "what is quartz made of, where does it
occur, and what measures it?": grep `entities.jsonl` for
`"id":"quartz"` to confirm the entity and read its `attributes`; then in
`relationships.jsonl` pull all three rows for `"subject":"quartz"` —
`COMPOSED_OF` → `silicon`, `oxygen`; `OCCURS_IN` → host-rock/location
entities; `MEASURED_BY` → instrument/concept entities. Each hop lands on
another entity ID, so traversal is a simple join over two files. For
bulk analysis, load both files into any JSONL-capable tool
(pandas `read_json(lines=True)`, DuckDB, `jq -c`) and group by
`predicate`; `graph_metadata.json` gives you the expected distribution
to sanity-check results against.

---

## 8. Synthesis Volumes Guide

`26_FINAL_SYNTHESIS/` — the integrative layer; read these to navigate the
whole corpus:

- **`complete_earth_science_synthesis.md`** (~3.4k words): single-account
  synthesis in 12 parts — I Origin, II Interior, III Surface/Plate
  Tectonics, IV Fluids, V Atmosphere & Climate, VI Biosphere &
  Biogeochemistry, VII Earth History, VIII Human Era, IX Cross-discipline
  connections, X Recurring themes, XI Established vs open questions,
  XII The corpus itself. Best single entry point for "what does the
  corpus collectively say about X".
- **`interdisciplinary_connections.md`** (~2.7k words): Part A master
  bridge index + Part B detailed descriptions of 15 named bridges
  (tectonics↔climate, ocean↔atmosphere, geochem↔biology, geophysics↔math,
  soil↔agriculture, paleontology↔evolution, hazards↔engineering,
  resources↔economics, hydrology↔climate, geodesy↔solid Earth,
  geochem↔tectonics, biogeochem↔climate, ecology↔geomorphology,
  remote sensing↔all, ESMs↔all).
- **`master_glossary.md`** (~5.7k words): alphabetical definitions across
  all departments.
- **`final_corpus_report.md`** (~3.2k words): honest audit — structure
  inventory, taxonomy coverage, deliverables checklist, quality notes,
  gap analysis, next steps. Read before citing or extending.
- **This file** (`corpus_navigation_index.md`): the navigational layer —
  how to find anything in the corpus without reading all ~780k words.

All four synthesis volumes were authored in the final integration pass
(`AG-W2H`, `AG-FIN14`, `AG-22`) and carry `status: final_synthesis` or
`first_pass_report` in their headers; they cite corpus paths inline, so
they double as a curated reading list.

Not produced (per report §5.3.9): `global_earth_system_model.md` (spec'd
Part XXII volume).

---

## 9. Metadata Conventions

**YAML headers.** Every `.md` file opens with front matter (`---` …
`---`, or in ~11 legacy files a fenced ```` ```yaml ```` block) carrying
at minimum `title` and `authoring_agent`; canonical fields per
`master_mission.md`: `id`, `title`, `department`, `subject`,
`authoring_agent`, `date`, `word_count`, `status`, `evidence_notes`.
IDs are agent-prefixed and heterogeneous (`AG03-TECT-01`,
`es-15-res-energy-…`); status vocabularies vary (`first_pass` ×79,
`completed`, `draft`, `final_synthesis`). The 2026-11-25 QA pass
normalized headers corpus-wide (see `coverage_audit.md` §3).

**Evidence labels.** Two tiers: (a) prose-level hedging per the mission's
evidence taxonomy — *established finding / strongly supported / widely
accepted model / active debate / preliminary / hypothesis / speculative
/ unknown* — used inconsistently (~18 files use explicit vocabulary);
(b) machine-readable labels: KG records carry `confidence`
(high/medium/low) + `verification_status`
(established/accepted/debated/unverified); JSONL DB records carry
`verification_status` (verified/unverified) + `source` provenance. Treat
YAML `word_count` fields as producer-reported approximations.

**Agent IDs.** Wave-1 specialists `AG-01`–`AG-22` (see
`agent_assignments.md` for ownership map); wave-2 `AG-W2*`; wave-3
`AG-W3*`; final-pass `AG-FIN*`; QA/audit `QA-agent`; synthesis/integration
`AG-W2H`; this index `AG-TP3`. Every KG record and most treatise headers
carry `provenance`/`authoring_agent`, so any claim can be traced to its
producing agent and date.

---

## 10. Recommended Reading Workflow

Depending on your goal, three entry paths through the corpus:

- **Learning the discipline:** start at
  `01_FOUNDATIONS/earth_system_science.md`, then the synthesis volume
  `26_FINAL_SYNTHESIS/complete_earth_science_synthesis.md` (its 12 parts
  mirror a full undergraduate-to-graduate arc), then drill into whichever
  department directory matches your interest using §1 above.
- **Answering a specific question:** use the §2 table to identify 1–3
  candidate treatises, check `20_REFERENCE_DATABASES/` and
  `23_KNOWLEDGE_GRAPH/` for structured facts, and finish with the
  relevant `21_CASE_STUDIES/` entry for a worked example. Verify the
  evidence posture via the hedging language and the record's
  `confidence`/`verification_status` fields (§9).
- **Extending or auditing the corpus:** read
  `00_MASTER_CONTROL/master_mission.md`, `master_taxonomy.md`, and
  `agent_assignments.md` first; check `25_QUALITY_ASSURANCE/coverage_audit.md`
  and `26_FINAL_SYNTHESIS/final_corpus_report.md` §6 for the known gap
  list (depth, DB coverage, regional coverage, missing synthesis volume,
  KG↔DB ID mapping) before adding content, so new work lands in the
  right place and follows the §9 metadata conventions.

---

## 11. Known Navigation Caveats

- ~90 empty scaffold directories exist as taxonomy placeholders.
- Overlaps flagged by QA: three coastal-geology files under
  `07_OCEANOGRAPHY/`; `14_GEODESY…/gis/` vs `gis_remote_sensing/`;
  merged-topic geomorphology/hydrology files.
- `20_REFERENCE_DATABASES/formations/` vs `geological_formations/` naming
  duplication (latter remains an empty scaffold).
- JSONL↔KG identifier mismatch (`min_quartz` vs `quartz`) needs a mapping
  pass before graph–DB joins.
- `progress_register.csv` marks all files `completed` = file-exists
  tracking, not review state; YAML `status` is authoritative.
