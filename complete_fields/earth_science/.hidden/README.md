# Earth Sciences Knowledge Corpus — Internal Notes

This hidden directory contains internal working documents for the corpus
(`north/earth_science/`). It is intentionally hidden from casual browsing.

## Contents

- `README.md` — this file.
- `plan.md` — edition roadmap: what exists in v1.0.0 and what is planned
  for future editions.


![Atmospheric CO₂ concentration (Mauna Loa-style)](assets/co2.png) <!-- asset:earth_science-co2.png -->

![Global mean sea level anomaly (cm, synthetic-realistic)](assets/sea_level.png) <!-- asset:earth_science-sea_level.png -->
## Corpus at a glance (v1.0.0, 2026-11-25)

- ~209 markdown treatises/reports, ~791,500 words
- 19 JSONL databases, 3,325+ structured records
- Knowledge graph: 1,959 entities / 2,843 relationships (v1.1.0)
- 49 country profiles, 20 method protocols, 85 case studies
- 890-term glossary, verified bibliography (275-entry source registry)
- All 33 taxonomy departments covered; QA audits in `25_QUALITY_ASSURANCE/`

## Conventions

- Every content file carries a YAML metadata header
  (`authoring_agent`, `date`, `status`, `word_count`).
- Evidence is labeled: established / strongly supported / widely accepted
  model / active debate / preliminary / hypothesis / speculative / unknown.
- No fabricated references, DOIs, or measurements — unverifiable items are
  marked `[UNVERIFIED]` or `verification_status: "unverified"`.
- Progress is tracked in `00_MASTER_CONTROL/` (register, manifest, log,
  unresolved tasks). Resume work from there.
