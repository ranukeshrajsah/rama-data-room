---
domain_id: AA-DISC-001
title: "Scientific Discoveries — directory index"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-discoveries40
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/40_SCIENTIFIC_DISCOVERIES/README.md
document_type: index
last_reviewed: 2026-11-24
---

# 40_SCIENTIFIC_DISCOVERIES — index

Master discovery database of the Astronomy & Astrophysics
Corpus: 120 landmark discoveries and first detections, from
ancient eclipse cycles to the James Webb Space Telescope
frontier. Each record covers what was discovered, date, object,
discoverer(s), instrument, method, evidence status, scientific
consequences, and primary publication.





## Files

- `discoveries.md` — narrative treatise; 120 entries organized
  into eight era/category sections (ancient & pre-telescopic;
  telescopic & photographic era; birth of astrophysics;
  galaxies & cosmology; compact objects & multi-wavelength
  astronomy; exoplanet science; modern cosmology &
  multi-messenger astronomy; frontiers). Includes synthesis,
  glossary, bibliography, and cross-references to corpus
  domains. ~18,000 words. DRAFT COMPLETE.
- `discoveries.csv` — machine-readable companion table; 120
  rows matching the treatise IDs (D-001 … D-120). Columns:
  `id, discovery_name, year, discoverer(s), object_type, method,
  instrument, evidence_status, significance, publication`.
  Evidence labels follow STANDARDS.md section 4. DRAFT COMPLETE.

## Coverage by section

| Section | Entries | Span |
|---------|---------|------|
| Ancient & pre-telescopic | D-001–D-014 (14) | c.3000 BCE–1729 |
| Telescopic & photographic | D-015–D-034 (20) | 1610–2005 |
| Birth of astrophysics | D-035–D-050 (16) | 1814–1924 |
| Galaxies & cosmology | D-051–D-070 (20) | 1924–1990 |
| Compact objects & multi-λ | D-071–D-081 (11) | 1912–1990 |
| Exoplanet science | D-082–D-094 (13) | 1992–2017 |
| Modern cosmology & multi-messenger | D-095–D-105 (11) | 1997–2024 |
| Frontiers | D-106–D-120 (15) | 1977–present |

## Conventions

- Dates/attributions reflect the peer-reviewed and historical
  literature; contested attributions (e.g., sunspot priority,
  Adams–Le Verrier, Fomalhaut b nature) are flagged in the
  evidence_status column.
- Unknown or model-dependent quantities are labeled per the
  evidence vocabulary; nothing is invented.
- Companion machine-readable data is in `discoveries.csv`;
  ingest into the knowledge graph via 46_KNOWLEDGE_GRAPH.

## Related corpus files

- `41_SCIENTISTS_AND_THINKERS/scientists.md` — biographies of
  the discoverers.
- `42_ACADEMIC_LITERATURE/literature.md` — publication venues
  and citation practices.
- `44_UNSOLVED_PROBLEMS/` — open questions raised by these
  discoveries (dark matter, dark energy, FRBs, Hubble tension).
- `32_CELESTIAL_OBJECT_DATABASE/`, `33_ASTRONOMICAL_CATALOGUES/`
  — object/catalogue identifiers used here.
- `29_SPACE_MISSIONS/`, `35_MISSION_ARCHIVE/` — mission context
  for space-based discoveries.
