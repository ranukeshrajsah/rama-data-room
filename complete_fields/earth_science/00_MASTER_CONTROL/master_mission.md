---
title: "Earth Sciences Knowledge Corpus — Master Mission"
department: 00_MASTER_CONTROL
authoring_agent: Devin (Chief Architect)
date: 2026-11-25
status: completed
corpus_id: earth_science
corpus_path: complete_fields/earth_science/00_MASTER_CONTROL/master_mission.md
document_type: meta
last_reviewed: 2026-11-25
---

# EARTH SCIENCES KNOWLEDGE CORPUS — MASTER MISSION

Status: ACTIVE — construction in progress.
Root: north/earth_science/






## Mission
Build a comprehensive, rigorous, interconnected Earth Sciences knowledge corpus covering the full domain: planetary origin, interior, physical/chemical systems, geological history, atmosphere, oceans, cryosphere, soils, ecosystems, resources, hazards, climate, landscapes, and human-Earth interactions.

## Operating principles
- Scientific correctness and depth over speed. No fabricated data, references, DOIs, measurements, or citations. Unverifiable claims are labeled "unverified".
- Evidence classification: established finding / strongly supported / widely accepted model / active debate / preliminary / hypothesis / speculative / unknown.
- Treatises must explain what, why, how, governing laws, measurement, modeling, evidence, limitations, and open questions — not just definitions.
- Earth-system integration: no discipline isolated from others.
- Progress register must stay truthful: completed / partially completed / blocked / unstarted.

## File conventions
- Markdown (.md) for treatises, manuals, syntheses.
- JSONL for databases/knowledge graph; CSV for registries.
- Every treatise file starts with a YAML-style metadata block: id, title, department, subject, authoring_agent, date, word_count, status, evidence notes.
- Units: SI default; note conversions where relevant.

### Metadata conventions (audit 2026-11-25 — see 25_QUALITY_ASSURANCE/terminology_audit/consistency_report.md)
- **authoring_agent** — three ID families, all valid; do NOT rewrite headers:
  - `AG-01` … `AG-22` — discipline subagents assigned in `00_MASTER_CONTROL/agent_assignments.md` (production wave 1).
  - `AG-W2A` … `AG-W2H`, `AG-W3A` … `AG-W3V` — wave-2/wave-3 workbench agents (letter suffix = agent, trailing letter = batch).
  - `AG-FIN1` … `AG-FIN12` — finalization agents; `AG-TP1` … `AG-TP6` — terminology/QA pass agents.
  - Non-agent values also occur: `Devin (Chief Architect)` (control documents), `QA-agent`, `QA/integration agent`. Quoted vs unquoted YAML scalars (`"AG-08"` vs `AG-08`) are cosmetic.
- **status** — observed vocabulary and meaning:
  - `first_pass` — first-pass treatise complete, pending QA pass (the dominant treatise status).
  - `draft` — working draft; `draft-complete` / `Treatise draft` — draft content finished, awaiting review.
  - `completed` — accepted/reviewed; `in_progress` — actively being written.
  - `proposal`, `draft_for_review`, `final_synthesis`, `first_edition_final` — planning/synthesis-document statuses.
  - Quoted (`"completed"`) vs unquoted status values are cosmetic.
- **date** — `2026-11-24` and `2026-11-25` are both valid production dates (corpus built across both days); quoted dates are cosmetic. Do not normalize.
- **word_count** — exact integers are verified accurate; `~NNNN` values are approximations (acceptable within ~20%). Most treatise headers omit word_count entirely; that is permitted.

## Continuation
All progress is persisted on disk. Resume from 00_MASTER_CONTROL/progress_register.csv and unresolved_tasks.md.
