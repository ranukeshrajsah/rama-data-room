---
title: "Agent Assignments — Earth Sciences Corpus"
department: 00_MASTER_CONTROL
authoring_agent: Devin (Chief Architect)
date: 2026-11-25
status: completed
corpus_id: earth_science
corpus_path: complete_fields/earth_science/00_MASTER_CONTROL/agent_assignments.md
document_type: document
last_reviewed: 2026-11-25
---

# AGENT ASSIGNMENTS — EARTH SCIENCES CORPUS

Chief Architect: Devin (supervisory, integration, QA).

Specialist subagents (production wave 1) — each owns treatise files; writes only inside assigned paths:

- AG-01 FOUNDATIONS → 01_FOUNDATIONS/ (foundations_of_earth_science.md, earth_system_science.md, methods_philosophy.md)
- AG-02 GEOLOGY CORE → 02_GEOLOGY/{physical_geology,mineralogy,petrology}/ (minerals_petrology_treatise.md, rock_cycle.md)
- AG-03 STRUCTURAL & TECTONICS → 02_GEOLOGY/{structural_geology,tectonics}/
- AG-04 HISTORICAL GEOLOGY & STRATIGRAPHY → 02_GEOLOGY/{historical_geology,stratigraphy}/
- AG-05 GEOPHYSICS & DEEP EARTH → 03_GEOPHYSICS/ + deep_earth/
- AG-06 SEISMOLOGY & HAZARDS → 03_GEOPHYSICS/seismology/ + 13_NATURAL_HAZARDS/
- AG-07 GEOCHEMISTRY → 04_GEOCHEMISTRY/
- AG-08 ECONOMIC GEOLOGY & RESOURCES → 02_GEOLOGY/economic_geology/ + 15_RESOURCES_AND_APPLIED_GEOSCIENCE/
- AG-09 VOLCANOLOGY & GEOTHERMAL → volcanology treatise in 02_GEOLOGY/physical_geology/volcanology_geothermal.md + 13_NATURAL_HAZARDS/volcanoes/
- AG-10 GEOMORPHOLOGY → 05_GEOMORPHOLOGY/
- AG-11 HYDROLOGY → 06_HYDROLOGY/
- AG-12 OCEANOGRAPHY → 07_OCEANOGRAPHY/
- AG-13 ATMOSPHERE, METEOROLOGY & CLIMATE → 08_ATMOSPHERE_AND_CLIMATE/
- AG-14 CRYOSPHERE → 09_CRYOSPHERE/
- AG-15 SOILS & BIOGEOCHEMISTRY → 10_SOIL_AND_BIOGEOCHEMISTRY/
- AG-16 PALEONTOLOGY → 11_PALEONTOLOGY/
- AG-17 ENVIRONMENTAL EARTH SCIENCE → 12_ENVIRONMENTAL_EARTH_SCIENCE/
- AG-18 GEODESY & GEOSPATIAL → 14_GEODESY_AND_GEOSPATIAL/
- AG-19 ENGINEERING GEOLOGY → 02_GEOLOGY/engineering_geology/
- AG-20 MATH, COMPUTATION & AI → 16_MATHEMATICS_AND_COMPUTATION/
- AG-21 EARLY EARTH & PLANETARY → 17_PLANETARY_AND_EARLY_EARTH/
- AG-22 REGIONAL: CONTINENTS → 18_REGIONAL_EARTH_SCIENCE/{africa,antarctica,asia,europe,north_america,south_america,oceania}/
- AG-23 REGIONAL: HIMALAYA/NEPAL + OCEAN BASINS → 18_REGIONAL_EARTH_SCIENCE/{himalaya,nepal,ocean_basins}/
- AG-24 METHODS & INSTRUMENTS → 19_METHODS_AND_INSTRUMENTS/
- AG-25 REFERENCE DATABASES → 20_REFERENCE_DATABASES/ (structured JSONL/CSV)
- AG-26 CASE STUDIES & FRONTIERS → 21_CASE_STUDIES/ + 22_RESEARCH_FRONTIERS/
- AG-27 SYNTHESIS & KNOWLEDGE GRAPH → 26_FINAL_SYNTHESIS/ + 23_KNOWLEDGE_GRAPH/ (runs last)

Wave-2 candidates (pending): coastal/marine geology deep-dive, polar/high-mountain, societal earth sciences, bibliography verification, QA audits.
