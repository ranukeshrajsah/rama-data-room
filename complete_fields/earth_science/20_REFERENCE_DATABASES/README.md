---
title: "20_REFERENCE_DATABASES"
authoring_agent: AG-20
date: 2026-11-24
purpose: Structured Earth-sciences reference database (part 20 of north/earth_science corpus)
license: internal corpus use
corpus_id: earth_science
corpus_path: complete_fields/earth_science/20_REFERENCE_DATABASES/README.md
document_type: index
last_reviewed: 2026-11-24
---

# 20_REFERENCE_DATABASES

Structured reference database for the Earth Sciences knowledge corpus.
Each file is **JSONL** (JSON Lines): one JSON object per line, UTF-8,
no trailing commas, no comments. This format is chosen for streaming,
deduplication, and incremental extension.











## Files

| File | Domain | Entries |
|---|---|---|
| `minerals.jsonl` | mineral species | 96 |
| `rocks.jsonl` | rock types | 50 |
| `elements_and_isotopes.jsonl` | elements, REE, isotopes | 63 |
| `tectonic_plates.jsonl` | plates/boundaries | 19 |
| `faults.jsonl` | notable faults | 10 |
| `volcanoes.jsonl` | notable volcanoes | 20 |
| `earthquakes.jsonl` | major historical earthquakes | 20 |
| `rivers.jsonl` | major river systems | 16 |
| `aquifers.jsonl` | major aquifers | 11 |
| `glaciers.jsonl` | major ice masses | 16 |
| `soils.jsonl` | USDA + WRB soil groups | 40 |
| `ocean_currents.jsonl` | major currents | 16 |
| `climate_indices.jsonl` | ENSO/NAO/AMO/PDO/IOD/MJO/AO/SAM/etc. | 12 |
| `equations.jsonl` | governing equations | 20 |
| `instruments.jsonl` | field/lab instruments | 24 |
| `models.jsonl` | Earth system models | 18 |
| `datasets.jsonl` | Earth observation datasets/missions | 21 |

![Global mean sea level anomaly (cm, synthetic-realistic)](assets/sea_level.png) <!-- asset:earth_science-sea_level.png -->

![Atmospheric CO₂ concentration (Mauna Loa-style)](assets/co2.png) <!-- asset:earth_science-co2.png -->

Total: 472 entries.

## Schema

Every line MUST contain at minimum:

- `id` — unique slug, lowercase, `prefix_name` convention
  (e.g., `min_quartz`, `rock_basalt`, `eq_1960_valdivia`,
  `plate_pacific`, `iso_18O`, `soil_usda_oxisol`).
- `name` — canonical name.
- `category` — domain-specific grouping.
- `source` — provenance (see below).
- `verification_status` — `"verified"` or `"unverified"`.

Optional fields (use only when confidently known; omit rather than guess):

- Minerals: `chemical_formula`, `crystal_system`, `hardness_mohs`,
  `density_g_cm3`, `cleavage`, `luster`, `streak`, `color`,
  `occurrence`, `formation_environment`, `associated_minerals`,
  `economic_importance`.
- Rocks: `composition`, `texture`, `formation_environment`,
  `diagnostic_features`.
- Elements/isotopes: `symbol`, `atomic_number`, `atomic_mass`,
  `crustal_abundance_percent`, `crustal_abundance_ppm`, `notes`.
- Plates: `plate_type`, `boundaries`, `key_features`.
- Faults/volcanoes/earthquakes: `location`, `fault_type`/`volcano_type`,
  `magnitude`, `magnitude_type`, `year`, `casualties`, `notes`.
- Rivers: `length_km`, `discharge_m3_s`.
- Aquifers: `aquifer_type`, `depth_m`.
- Soils: `texture`, `formation`, `diagnostic_features`.
- Climate indices: `timescale`, `location`, `measure`, `description`.
- Equations: `formula`, `variables`, `units`, `assumptions`, `domain`.
- Instruments/models/datasets: `domain`, `operator`, `description`.

## Provenance rules

1. **Only include real, well-established entries.** No invented
   minerals, plates, earthquakes, or instruments.
2. **Numeric values must be defensible.** Density, Mohs hardness, and
   atomic mass are standard values; earthquake magnitudes use modern
   scales (moment magnitude) where the original event predates them —
   older entries are marked `magnitude_type` accordingly and, where
   estimates are used, flagged.
3. **Casualty figures are approximate and often contested** — always
   include `~` and prefer ranges/estimates for pre-instrumental events.
4. **`verification_status` field**: use `"verified"` for entries backed
   by standard references (e.g., Deer-Howie-Zussman for minerals,
   USGS catalog for earthquakes, published plate models for plates).
   Use `"unverified"` for entries that are real but where a specific
   attribute is uncertain or approximate.
5. **Do not fabricate DOIs, identifiers, or URLs.** If a DOI or
   identifier cannot be confirmed, omit it entirely.
6. **No emoji or decorative characters** in data files.

## Extending

To add entries:

1. Choose the correct file (or create a new one with a consistent
   `id` prefix).
2. Ensure `id` is unique across the corpus — check with
   `grep -h '"id"' *.jsonl | sort | uniq -d`.
3. Keep one object per line; validate with
   `python3 -c "import json,sys; [json.loads(l) for l in open(f) if l.strip()]"`.
4. Add a row to the table above with the new count.
5. Set `verification_status` honestly — `unverified` is acceptable for
   real but poorly-documented entries.

## Notes on categories present

The empty subdirectories (`mineral/`, `rock/`, etc.) from earlier corpus
planning are intentionally unused — all reference databases are flat
JSONL files in this directory for consistency and tooling simplicity.
