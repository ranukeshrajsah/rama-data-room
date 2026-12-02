---
id: QA-CONSISTENCY-001
title: "Corpus Consistency Audit — Metadata Headers, Cross-References, and Stub Files"
department: 25_QUALITY_ASSURANCE
authoring_agent: AG-TP6
date: 2026-11-25
status: completed
status_note: Read-only audit plus safe documentation/cross-link fixes; no treatise headers rewritten.
evidence_notes: All counts computed programmatically over the 205 .md files under north/earth_science/ on 2026-11-25.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/25_QUALITY_ASSURANCE/terminology_audit/consistency_report.md
document_type: document
last_reviewed: 2026-11-25
---

# Consistency Report — Earth Sciences Corpus

Scope: all `**/*.md` files under `north/earth_science/` (205 files). Method: scripted header-field extraction, word-count recomputation (`wc -w` equivalent), and relative-path link resolution for every `*.md` reference found in file bodies.




## 1. Agent ID formats — DOCUMENTED, not rewritten

Observed `authoring_agent` values fall into four families:

| Family | Count range | Meaning |
|---|---|---|
| `AG-01` … `AG-22` | ~60 files | Discipline subagents per `00_MASTER_CONTROL/agent_assignments.md` (wave 1) |
| `AG-W2A`–`AG-W2H`, `AG-W3A`–`AG-W3V` | ~45 files | Wave-2/3 workbench agents; letter suffix = agent, trailing letter = batch |
| `AG-FIN1`–`AG-FIN12` | ~80 files | Finalization agents |
| `AG-TP1`–`AG-TP6`, `Devin (Chief Architect)`, `QA-agent`, `QA/integration agent` | ~20 files | QA/terminology passes, control docs, integration |

Mixed quoted (`"AG-08"`) and unquoted (`AG-08`) YAML scalars are cosmetic.

**Action:** documented the scheme in `00_MASTER_CONTROL/master_mission.md` under "Metadata conventions". No headers rewritten — all variants are legitimate and rewriting ~200 files would risk more inconsistency than it fixes.

## 2. Status vocabulary — DOCUMENTED

Observed values: `first_pass` (116), `completed` (22 + 4 quoted), `draft` (17), `draft-complete` (3), `in_progress` (3), `Treatise draft` (2), `final_synthesis` (2), `draft_for_review` (1), `proposal` (1), `first_edition_final` (1), and `MISSING` (29 — mostly control/reference files and the 20 protocol files, which use a different header shape).

**Action:** documented each value's meaning in `master_mission.md`. `first_pass` = complete first-pass treatise pending QA; `draft`/`draft-complete`/`Treatise draft` = draft-stage; `completed` = accepted; `in_progress` = active; the rest are planning/synthesis-document statuses. No normalization performed.

## 3. Date fields — DOCUMENTED

`2026-11-24` (124 files) and `2026-11-25` (73 files) are both valid production dates — the corpus was built across both days; 8 files use quoted dates (cosmetic). **Action:** documented in `master_mission.md`. No changes.

## 4. Word-count verification — PASS

55 files declare `word_count`. Verified all 55 (exceeds the ~20-file sample request):

- **Exact integer declarations** (e.g. `word_count: 5018`): all match actual `wc -w` counts within ±3 words (ratio 0.99–1.01). No fixes needed.
- **Approximate declarations** (`~NNNN`): all within tolerance. Two largest deviations, both marked approximate and acceptable:
  - `26_FINAL_SYNTHESIS/final_corpus_report.md`: declared `~3800`, actual 3110 (0.82×)
  - `15_RESOURCES_AND_APPLIED_GEOSCIENCE/mineral_resources/critical_minerals_and_supply_chains.md`: declared `~6000`, actual 5023 (0.84×)
- 150 files omit `word_count` — permitted per `master_mission.md` conventions.
- Note: the three `07_OCEANOGRAPHY` coastal files received ~30-word "See also" notes after this audit; their declared counts (5018/5118) remain within tolerance.

## 5. Cross-references — PASS (no broken treatise links)

Scanned every `*.md` mention in all 205 files and resolved each against the corpus tree. **13 unresolved references found; none are broken treatise-to-treatise links:**

| Location | Reference | Verdict |
|---|---|---|
| `00_MASTER_CONTROL/agent_assignments.md` (4 refs) | `methods_philosophy.md`, `minerals_petrology_treatise.md`, `rock_cycle.md`, `volcanology_geothermal.md` | Planned filenames in the assignment spec; actual files were named differently. Historical planning doc — left as-is. |
| `00_MASTER_CONTROL/master_taxonomy.md` | `16_.../foundations_volume.md` | Planned volume path; not produced under that name. |
| `23_KNOWLEDGE_GRAPH/graph_expansion/graph_expansion_plan.md` (3 refs) | `02_GEOLOGY/x.md`, `CHANGELOG.md` (×2), `02_GEOLOGY/plate_tectonics.md` | JSON schema example (`x.md`) and future-release artifacts in a plan document — illustrative, not links. |
| `26_FINAL_SYNTHESIS/corpus_navigation_index.md` | `global_earth_system_model.md` | Explicitly documented as "Not produced" — intentional. |
| `26_FINAL_SYNTHESIS/final_corpus_report.md` | `synthesis.md`, `global_earth_system_model.md` (×2) | Table noting planned volume names and where the substance actually lives — intentional. |

**Action:** no fixes required; all unresolved references are documented placeholders, examples, or historical assignment specs.

## 6. Coastal/marine near-duplicates — CROSS-LINKS ADDED

Three files cover overlapping coastal ground:

- `07_OCEANOGRAPHY/geological/coastal_marine_geology.md` (5,018 w, status `draft`)
- `07_OCEANOGRAPHY/coastal/coastal_oceanography.md` (5,118 w, `first_pass`)
- `07_OCEANOGRAPHY/coastal/coastal_marine_geology_deep.md` (~5,000 w, `first_pass`; explicitly a "deep-dive companion" to the first)

They are complementary rather than true duplicates (geology vs. oceanography vs. deep geology), but none had explicit file-level cross-references. **Action:** added a `> **See also:**` blockquote with relative markdown links immediately after each YAML header, pointing at the other two files. All three links verified to resolve.

## 7. Empty/stub files — PASS

Only 5 files are under 500 words, all legitimate short control documents in `00_MASTER_CONTROL/`:

| Words | File |
|---|---|
| 134 | `execution_log.md` |
| 217 | `master_mission.md` (pre-edit; now ~300) |
| 266 | `agent_assignments.md` |
| 412 | `unresolved_tasks.md` |
| 437 | `master_taxonomy.md` |

No stub or empty treatise files found. Every treatise in departments 01–26 is ≥ ~3,000 words.

## Summary of changes made

1. `00_MASTER_CONTROL/master_mission.md` — added "Metadata conventions" subsection documenting agent-ID families, status vocabulary, dual production dates, and word_count tolerance rules.
2. `07_OCEANOGRAPHY/geological/coastal_marine_geology.md` — added See-also links to both `coastal/` files.
3. `07_OCEANOGRAPHY/coastal/coastal_oceanography.md` — added See-also links to `geological/coastal_marine_geology.md` and `coastal_marine_geology_deep.md`.
4. `07_OCEANOGRAPHY/coastal/coastal_marine_geology_deep.md` — added See-also links to `geological/coastal_marine_geology.md` and `coastal_oceanography.md`.

No YAML headers were rewritten; all fixes were additive documentation or cross-links.
