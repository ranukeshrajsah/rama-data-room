---
domain_id: EV-00-004
title: Metadata Schema — YAML Frontmatter Specification for the Evolutionary Biology Corpus
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-arch
keywords: [metadata, YAML frontmatter, schema, domain_id, versioning, controlled vocabulary]
evidence_labels: [ESTABLISHED]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/00_CORPUS_ARCHITECTURE/METADATA_SCHEMA.md
document_type: document
last_reviewed: 2026-11-25
---

# Metadata Schema — YAML Frontmatter Specification

## Abstract

This document specifies the complete YAML frontmatter schema for every file in the corpus. The frontmatter is the machine-readable contract between content files and the corpus's tooling: it encodes identity (`domain_id`), provenance (`author_agent`, `created`, `last_updated`), versioning (`version`, `status`), discovery (`keywords`), and epistemic status (`evidence_labels`). The schema is deliberately minimal — every field must earn its place — but sufficient to support automated indexing, cross-referencing, quality auditing, and future editions. This specification covers field definitions, value formats, controlled vocabularies, assignment rules for `domain_id` across the 25 parts, keyword normalization, and versioning conventions for future editions.

## Keywords

metadata; YAML frontmatter; schema; domain_id; versioning; controlled vocabulary

## 1. Design Principles

### 1.1 Minimal but sufficient

The schema contains nine fields. Each field serves at least one of four functions:

- **Identity:** `domain_id` uniquely identifies the file.
- **Discovery:** `title`, `keywords` enable search and retrieval.
- **Provenance:** `author_agent`, `created`, `last_updated` track authorship and history.
- **Status:** `version`, `status`, `evidence_labels` communicate the file's maturity and epistemic character.

Fields that do not serve these functions (e.g., `word_count`, `reading_level`) are excluded to keep the schema stable and easy to validate.

### 1.2 Human-readable and machine-readable

The frontmatter is YAML, which is both human-readable and parseable by standard tools. Values are simple scalars or lists; no nested structures are permitted. This keeps validation trivial and prevents schema drift.

### 1.3 Forward-compatible

Unknown fields are ignored by current tooling but preserved in the file. This allows future editions to add fields (e.g., `reviewed_by`, `supersedes`) without breaking existing files.

## 2. Field Specifications

### 2.1 `domain_id`

**Format:** `EV-<PART>-<NNN>`

**Description:** Unique identifier for the file. The `<PART>` component is the two-digit directory number (e.g., `02` for Part I, `09` for Part VIII). The `<NNN>` component is the three-digit chapter number (e.g., `001` for Chapter 1, `033` for Chapter 33). For files that do not correspond to a numbered chapter (e.g., the master index, corpus architecture docs), the `<NNN>` component is a three-digit sequence number within the `00` part (e.g., `EV-00-001` for MASTER_INDEX, `EV-00-002` for CORPUS_ARCHITECTURE).

**Examples:**
- `EV-02-001` — Chapter 1, Introduction to Evolutionary Biology (Part I, directory `02_FOUNDATIONS_AND_HISTORY`)
- `EV-09-033` — Chapter 33, Molecular Evolution (Part VIII, directory `09_MOLECULAR_AND_GENOMIC_EVOLUTION`)
- `EV-24-100` — Chapter 100, Integrated Evolutionary Knowledge Graph (Part XXIII, directory `24_INTEGRATION_GOVERNANCE_AND_QUALITY`)
- `EV-25-999` — Glossary (Part XXV, directory `25_GLOSSARY_AND_TERMINOLOGY`)
- `EV-00-001` — MASTER_INDEX (architecture file, directory `00_CORPUS_ARCHITECTURE`)

**Rules:**
- `domain_id` is assigned at file creation and **never changes**, even if the file is moved or renamed.
- The `<PART>` component matches the leading digits of the directory name.
- The `<NNN>` component matches the chapter number for chapters; for non-chapter files, it is a sequential identifier within the part.
- `domain_id` values are unique across the entire corpus.

### 2.2 `title`

**Format:** String, title case.

**Description:** Human-readable title of the file. For chapters, this is the chapter title (e.g., "Molecular Evolution"). For meta-documents, it is the document title (e.g., "Corpus Architecture — Design Rationale").

**Rules:**
- Use title case (capitalize major words).
- Do not include the chapter number in the title; the number is implicit in `domain_id` and the `#` heading.
- Titles may be refined in future editions, but the `domain_id` remains stable.

### 2.3 `version`

**Format:** Semantic version string (`MAJOR.MINOR`).

**Description:** Version of the file. The initial version is `0.1` for all files in the First Edition. Minor updates (typo fixes, clarifications, minor content additions) increment the minor version (`0.1` → `0.2`). Major structural changes (rewriting sections, changing scope) increment the major version (`0.1` → `1.0`).

**Rules:**
- Version `0.x` indicates draft or pre-release status.
- Version `1.x` and above indicates published status.
- Version numbers are monotonically increasing; they never decrease.
- The corpus-level version is tracked separately in `CORPUS_VERSION.md` (to be created in a future edition).

### 2.4 `status`

**Format:** Enum: `DRAFT`, `REVIEW`, `PUBLISHED`.

**Description:** Lifecycle status of the file.

**Values:**
- `DRAFT` — File is being written or revised; not yet ready for review.
- `REVIEW` — File is under peer review; may receive feedback.
- `PUBLISHED` — File has been reviewed and approved; considered stable.

**Rules:**
- All files in the First Edition are `DRAFT`.
- Status transitions are `DRAFT` → `REVIEW` → `PUBLISHED`. A file may be returned to `DRAFT` or `REVIEW` if major revisions are needed.
- `PUBLISHED` files may still receive minor updates (version increments) without changing status.

### 2.5 `created`

**Format:** ISO 8601 date (`YYYY-MM-DD`).

**Description:** Date the file was first created.

**Rules:**
- Use the date of first write, not the date of last modification.
- Dates are in UTC.
- The `created` date never changes, even if the file is substantially rewritten.

### 2.6 `last_updated`

**Format:** ISO 8601 date (`YYYY-MM-DD`).

**Description:** Date the file was last modified.

**Rules:**
- Update this field whenever the file content changes, including typo fixes.
- Dates are in UTC.
- This field is used by tooling to identify stale files and prioritize review.

### 2.7 `author_agent`

**Format:** String, lowercase with hyphens.

**Description:** Identifier of the agent or human who authored the file.

**Examples:**
- `evo-agent-arch` — Architecture agent (this file's author)
- `evo-agent-ch33` — Chapter 33 author
- `human-reviewer-01` — Human reviewer

**Rules:**
- Use a consistent naming convention: `evo-agent-<role>` for agents, `human-<role>` for humans.
- The `author_agent` field records the *primary* author; co-authors may be listed in a separate field if needed (not currently required).
- This field does not change when the file is edited by a different agent; it records original authorship.

### 2.8 `keywords`

**Format:** YAML list of strings, lowercase, hyphenated.

**Description:** Search keywords for the file. Used for indexing and retrieval.

**Rules:**
- Use lowercase, hyphenated terms (e.g., `natural-selection`, not `Natural Selection` or `natural_selection`).
- Limit to 5–10 keywords per file.
- Keywords should be specific enough to distinguish the file from others (e.g., `molecular-clock` rather than `evolution`).
- Use a controlled vocabulary where possible (see Section 4).

**Examples:**
```yaml
keywords: [molecular-evolution, neutral-theory, mutation-rate, molecular-clock, comparative-genomics]
```

### 2.9 `evidence_labels`

**Format:** YAML list of strings from the controlled vocabulary.

**Description:** Evidence categories used in the file. See `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md` for the full specification.

**Controlled vocabulary:**
- `ESTABLISHED` — Categories 1–3 and 7 (observed, demonstrated, historical reconstruction, consensus).
- `EMERGING` — Categories 4–6 (comparative, genomic inference, theoretical prediction).
- `HYPOTHESIS` — Category 8 (active research hypothesis).
- `CONTESTED` — Category 9 (contested interpretation).
- `HISTORICAL` — Category 3 specifically (historical reconstruction).

**Rules:**
- List only the labels actually used in the file.
- A file may have multiple labels (e.g., `[ESTABLISHED, CONTESTED]`).
- The `evidence_labels` field does not label individual claims; it signals which categories appear in the chapter.
- Individual claims are labeled inline using the full category names (e.g., `[ESTABLISHED]`, `[CONTESTED]`).

## 3. Complete Frontmatter Template

```yaml
---
domain_id: EV-<PART>-<NNN>
title: <Title>
version: 0.1
status: DRAFT
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
author_agent: evo-agent-<role>
keywords: [k1, k2, k3]
evidence_labels: [ESTABLISHED]
---
```

## 4. Keyword Normalization

### 4.1 Controlled vocabulary

The corpus maintains a controlled vocabulary of keywords to ensure consistency. The vocabulary is organized by domain:

**Core concepts:** `evolution`, `natural-selection`, `genetic-drift`, `gene-flow`, `mutation`, `recombination`, `speciation`, `adaptation`, `fitness`, `heritability`, `population-genetics`, `molecular-evolution`, `phylogenetics`, `comparative-methods`, `experimental-evolution`, `evo-devo`, `macroevolution`, `microevolution`, `human-evolution`, `microbial-evolution`, `behavioral-evolution`, `coevolution`, `convergence`, `divergence`, `hybridization`, `introgression`, `domestication`, `artificial-selection`, `neutral-theory`, `extended-synthesis`, `evidence-classification`, `knowledge-graph`, `metadata`, `corpus-architecture`.

**Organismal groups:** `bacteria`, `archaea`, `eukaryotes`, `animals`, `plants`, `fungi`, `protists`, `viruses`, `primates`, `hominins`, `mammals`, `birds`, `fish`, `insects`, `parasites`.

**Methods:** `phylogenetics`, `population-genomics`, `comparative-genomics`, `ancient-dna`, `molecular-clocks`, `fossil-record`, `experimental-evolution`, `simulation`, `bioinformatics`, `machine-learning`.

**Theoretical frameworks:** `modern-synthesis`, `neutral-theory`, `extended-evolutionary-synthesis`, `inclusive-fitness`, `multilevel-selection`, `kin-selection`, `game-theory`, `adaptive-dynamics`, `coalescent-theory`.

### 4.2 Normalization rules

- **Case:** All keywords are lowercase.
- **Separators:** Use hyphens (`-`), not underscores or spaces.
- **Singular vs. plural:** Use singular form (e.g., `mutation`, not `mutations`).
- **Abbreviations:** Avoid unless universally recognized (e.g., `dna`, `rna`, `hgt` are acceptable; `ml` for machine learning is not — use `machine-learning`).
- **Synonyms:** Use the controlled vocabulary term, not synonyms (e.g., use `natural-selection`, not `selection` or `survival-of-the-fittest`).

### 4.3 Adding new keywords

New keywords may be proposed when a chapter introduces a concept not covered by the existing vocabulary. Proposals are reviewed by the governance team (Chapter 103) and added to the controlled vocabulary if approved. Until approval, authors may use descriptive keywords, but should note the proposal in the chapter's metadata.

## 5. `domain_id` Assignment Rules

### 5.1 Chapter files

For a chapter file, `domain_id` is `EV-<PART>-<NNN>` where:
- `<PART>` is the two-digit directory number (e.g., `02` for Part I).
- `<NNN>` is the three-digit chapter number (e.g., `001` for Chapter 1, `033` for Chapter 33).

**Examples:**
- Chapter 1 (Part I, directory `02_FOUNDATIONS_AND_HISTORY`): `EV-02-001`
- Chapter 33 (Part VIII, directory `09_MOLECULAR_AND_GENOMIC_EVOLUTION`): `EV-09-033`
- Chapter 100 (Part XXIII, directory `24_INTEGRATION_GOVERNANCE_AND_QUALITY`): `EV-24-100`

### 5.2 Non-chapter files

For files that do not correspond to a numbered chapter (e.g., architecture docs, the master index), `domain_id` is `EV-00-<NNN>` where `<NNN>` is a three-digit sequence number within the `00_CORPUS_ARCHITECTURE` directory.

**Examples:**
- `MASTER_INDEX.md`: `EV-00-001`
- `CORPUS_ARCHITECTURE.md`: `EV-00-002`
- `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md`: `EV-00-003`
- `METADATA_SCHEMA.md`: `EV-00-004`
- `KNOWLEDGE_GRAPH_SPECIFICATION.md`: `EV-00-005`

### 5.3 Encyclopedia files

Encyclopedia volumes use the same `domain_id` scheme as chapters, with the chapter number matching the encyclopedia chapter (91–99). Individual entries within an encyclopedia do not have separate `domain_id`s; they are identified by their position within the chapter file.

### 5.4 Glossary

The glossary file uses `domain_id: EV-25-999` (or similar), where `25` is the directory number for `25_GLOSSARY_AND_TERMINOLOGY` and `999` is a reserved sequence number for non-chapter files.

## 6. Versioning for Future Editions

### 6.1 File-level versioning

Each file's `version` field tracks its own revision history. When a file is updated:

- **Minor update** (typo fix, clarification, minor content addition): increment minor version (`0.1` → `0.2`).
- **Major update** (rewriting sections, changing scope, new evidence): increment major version (`0.1` → `1.0`).

The `last_updated` field is updated to the current date. The `created` field never changes.

### 6.2 Corpus-level versioning

The corpus as a whole has a version number, tracked in `CORPUS_VERSION.md` (to be created in a future edition). The corpus version follows semantic versioning:

- **Major version** (e.g., `1.0` → `2.0`): structural changes, new parts, reorganized chapters.
- **Minor version** (e.g., `1.0` → `1.1`): new chapters, significant content additions.
- **Patch version** (e.g., `1.0` → `1.0.1`): typo fixes, minor corrections.

The First Edition is corpus version `1.0.0` (when published). All files are version `0.1` during drafting.

### 6.3 Cross-referencing stability

`domain_id` values are stable across editions. If a chapter is renumbered (e.g., due to insertion of a new chapter), the `domain_id` remains unchanged. Cross-references use `domain_id` as the canonical identifier, with chapter numbers provided for human readability.

## 7. Validation Rules

### 7.1 Required fields

All nine fields (`domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `keywords`, `evidence_labels`) are required. Missing fields are validation errors.

### 7.2 Format validation

- `domain_id` must match the pattern `EV-\d{2}-\d{3}`.
- `version` must match the pattern `\d+\.\d+(\.\d+)?`.
- `status` must be one of `DRAFT`, `REVIEW`, `PUBLISHED`.
- `created` and `last_updated` must be valid ISO 8601 dates.
- `keywords` must be a list of lowercase, hyphenated strings.
- `evidence_labels` must be a list of strings from the controlled vocabulary.

### 7.3 Uniqueness

`domain_id` values must be unique across the corpus. Duplicate `domain_id`s are validation errors.

### 7.4 Consistency

- The `<PART>` component of `domain_id` must match the leading digits of the directory name.
- The `<NNN>` component must match the chapter number for chapter files.
- The `title` should match the `#` heading in the file body (allowing for minor formatting differences).

## 8. Examples

### Example 1: Chapter file

```yaml
---
domain_id: EV-09-033
title: Molecular Evolution
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-ch33
keywords: [molecular-evolution, neutral-theory, mutation-rate, molecular-clock, comparative-genomics]
evidence_labels: [ESTABLISHED, CONTESTED]
---
```

### Example 2: Encyclopedia file

```yaml
---
domain_id: EV-23-092
title: Mechanisms — Encyclopedia
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-enc92
keywords: [encyclopedia, mechanisms, natural-selection, genetic-drift, mutation]
evidence_labels: [ESTABLISHED]
---
```

### Example 3: Architecture file

```yaml
---
domain_id: EV-00-004
title: Metadata Schema — YAML Frontmatter Specification
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-arch
keywords: [metadata, YAML, frontmatter, schema, domain_id, versioning, controlled-vocabulary]
evidence_labels: [ESTABLISHED]
---
```

## 9. Detailed Field Guidance

### 9.1 `domain_id` — Extended Discussion

The `domain_id` is the most important field in the schema because it is the primary key for the entire corpus. Every other field can be modified without breaking references; `domain_id` cannot.

**Assignment strategy:**

- **Part I (Foundations):** `EV-02-001` through `EV-02-003` for Chapters 1–3.
- **Part II (Genetic Foundations):** `EV-03-004` through `EV-03-008` for Chapters 4–8.
- **Part III (Mechanisms):** `EV-04-009` through `EV-04-014` for Chapters 9–14.
- **Part IV (Theory & Models):** `EV-05-015` through `EV-05-019` for Chapters 15–19.
- **Part V (Speciation):** `EV-06-020` through `EV-06-023` for Chapters 20–23.
- **Part VI (Macroevolution):** `EV-07-024` through `EV-07-028` for Chapters 24–28.
- **Part VII (Evo-Devo):** `EV-08-029` through `EV-08-032` for Chapters 29–32.
- **Part VIII (Molecular & Genomic):** `EV-09-033` through `EV-09-037` for Chapters 33–37.
- **Part IX (History of Life):** `EV-10-038` through `EV-10-044` for Chapters 38–44.
- **Part X (Paleontology):** `EV-11-045` through `EV-11-048` for Chapters 45–48.
- **Part XI (Ecology):** `EV-12-049` through `EV-12-052` for Chapters 49–52.
- **Part XII (Behavior):** `EV-13-053` through `EV-13-056` for Chapters 53–56.
- **Part XIII (Human Evolution):** `EV-14-057` through `EV-14-062` for Chapters 57–62.
- **Part XIV (Microbes/Viruses/Parasites):** `EV-15-063` through `EV-15-065` for Chapters 63–65.
- **Part XV (Applied):** `EV-16-066` through `EV-16-069` for Chapters 66–69.
- **Part XVI (Domestication):** `EV-17-070` through `EV-17-071` for Chapters 70–71.
- **Part XVII (Methods):** `EV-18-072` through `EV-18-076` for Chapters 72–76.
- **Part XVIII (Computational):** `EV-19-077` through `EV-19-079` for Chapters 77–79.
- **Part XIX (Philosophy):** `EV-20-080` through `EV-20-082` for Chapters 80–82.
- **Part XX (Frontiers):** `EV-21-083` through `EV-21-088` for Chapters 83–88.
- **Part XXI (Case Studies):** `EV-22-089` through `EV-22-090` for Chapters 89–90.
- **Part XXII (Encyclopedias):** `EV-23-091` through `EV-23-099` for Chapters 91–99.
- **Part XXIII (Integration):** `EV-24-100` for Chapter 100.
- **Part XXIV (Governance):** `EV-24-101` through `EV-24-104` for Chapters 101–104.
- **Part XXV (Glossary):** `EV-25-999` for the Glossary.

**Edge cases:**

- **Shared directories:** Parts XXIII and XXIV share directory `24_`. The `<PART>` component is `24` for both, and the `<NNN>` component distinguishes them (100–104).
- **Architecture files:** Files in `00_CORPUS_ARCHITECTURE/` use `EV-00-<NNN>` where `<NNN>` is a sequential identifier (001–005 for the five architecture documents).
- **Future chapters:** If a new chapter is added, it receives the next available `<NNN>` within its part. If a new part is added, it receives the next available directory number (e.g., `26_` for a hypothetical Part XXVI).

### 9.2 `title` — Extended Discussion

Titles should be concise but descriptive. For chapters, the title is the chapter title (e.g., "Molecular Evolution"). For encyclopedia volumes, the title includes the volume topic (e.g., "Mechanisms — Encyclopedia"). For architecture documents, the title describes the document's purpose (e.g., "Metadata Schema — YAML Frontmatter Specification").

**Formatting rules:**

- Use title case (capitalize major words).
- Do not include the chapter number or `domain_id` in the title.
- Do not use abbreviations unless they are universally recognized (e.g., "DNA" is acceptable; "ML" for machine learning is not — use "Machine Learning").
- For multi-part titles, use an em dash (—) as a separator (e.g., "Corpus Architecture — Design Rationale").

### 9.3 `version` — Extended Discussion

Version numbers follow semantic versioning (`MAJOR.MINOR`). The First Edition uses `0.1` for all files to indicate draft status. When a file is published, it transitions to `1.0`. Subsequent updates increment the minor version (`1.1`, `1.2`, ...) for minor changes and the major version (`2.0`) for major revisions.

**Version history example:**

- `0.1` — Initial draft.
- `0.2` — Minor revisions after self-review.
- `1.0` — Published after peer review.
- `1.1` — Minor update (typo fix, clarification).
- `2.0` — Major revision (new section added, scope expanded).

**Rules:**

- Version numbers are monotonically increasing; they never decrease.
- A file may skip versions (e.g., `0.1` → `0.3`) if intermediate versions were never released, but this is discouraged.
- The `last_updated` field should reflect the date of the most recent version change.

### 9.4 `status` — Extended Discussion

The `status` field tracks the file's lifecycle:

- `DRAFT` — File is being written or revised; not yet ready for review.
- `REVIEW` — File is under peer review; may receive feedback.
- `PUBLISHED` — File has been reviewed and approved; considered stable.

**Transition rules:**

- `DRAFT` → `REVIEW`: Author submits file for peer review.
- `REVIEW` → `PUBLISHED`: Peer review complete; file approved for publication.
- `REVIEW` → `DRAFT`: Peer review identifies major issues; file returned to author for revision.
- `PUBLISHED` → `REVIEW`: Major new evidence or error discovered; file reopened for review.
- `PUBLISHED` → `DRAFT`: File requires major revision (rare; usually `PUBLISHED` → `REVIEW` is used).

**Special cases:**

- Architecture documents (e.g., `METADATA_SCHEMA.md`) may remain `DRAFT` for extended periods as they are refined.
- Encyclopedia entries may be `PUBLISHED` while the corresponding main chapter is still `DRAFT`, if the entry is based on established knowledge.

### 9.5 `created` and `last_updated` — Extended Discussion

These fields track the file's history. `created` is the date of first write; `last_updated` is the date of the most recent modification.

**Rules:**

- Use ISO 8601 date format (`YYYY-MM-DD`).
- Dates are in UTC.
- `created` never changes, even if the file is substantially rewritten.
- `last_updated` is updated whenever the file content changes, including typo fixes.
- For files that are updated frequently, `last_updated` may be updated multiple times per day; only the date (not the time) is recorded.

**Automated updates:**

- Tools may automatically update `last_updated` when a file is modified.
- Authors should verify that `last_updated` is correct before submitting for review.
- `last_updated` is used by tooling to identify stale files (e.g., files not updated in over a year).

### 9.6 `author_agent` — Extended Discussion

The `author_agent` field identifies the primary author of the file. For agent-authored files, this is the agent's identifier (e.g., `evo-agent-arch`). For human-authored files, this is the human's identifier (e.g., `human-reviewer-01`).

**Naming conventions:**

- Agents: `evo-agent-<role>` (e.g., `evo-agent-ch33` for Chapter 33 author).
- Humans: `human-<role>` (e.g., `human-reviewer-01` for a reviewer).
- Collaborative: If multiple authors contribute equally, the primary author is listed; co-authors may be noted in the file body or in a separate `contributors` field (not currently required).

**Rules:**

- `author_agent` records original authorship; it does not change when the file is edited by a different agent.
- For files that are substantially rewritten by a different author, the `author_agent` may be updated, but the `created` date remains unchanged.
- The `author_agent` field does not imply endorsement; it is a provenance marker, not a credit line.

### 9.7 `keywords` — Extended Discussion

Keywords enable search and retrieval. They should be specific enough to distinguish the file from others, but broad enough to be useful.

**Selection strategy:**

- Include the file's primary topic (e.g., `molecular-evolution` for Chapter 33).
- Include 2–4 related concepts (e.g., `neutral-theory`, `mutation-rate`, `molecular-clock`).
- Include the file's type if relevant (e.g., `encyclopedia`, `case-study`, `governance`).
- Limit to 5–10 keywords per file.

**Examples:**

- Chapter 33 (Molecular Evolution): `[molecular-evolution, neutral-theory, mutation-rate, molecular-clock, comparative-genomics]`
- Chapter 100 (Knowledge Graph): `[knowledge-graph, semantic-network, evolutionary-biology, nodes, edges, provenance]`
- MASTER_INDEX: `[table-of-contents, corpus-architecture, master-index, evolutionary-biology, reference-work]`

### 9.8 `evidence_labels` — Extended Discussion

The `evidence_labels` field lists the evidence categories used in the file. It does not label individual claims; it signals which categories appear in the chapter.

**Selection strategy:**

- Include only the labels actually used in the file.
- A file may have multiple labels (e.g., `[ESTABLISHED, CONTESTED]`).
- The order of labels does not matter, but consistency is preferred (e.g., always list `ESTABLISHED` first if present).

**Common patterns:**

- **Consensus chapters:** `[ESTABLISHED]` (e.g., Chapter 3, Fundamental Concepts).
- **Theory chapters:** `[ESTABLISHED, EMERGING]` (e.g., Chapter 17, Mathematical Evolutionary Theory).
- **Controversy chapters:** `[ESTABLISHED, CONTESTED]` (e.g., Chapter 16, Extended Evolutionary Synthesis).
- **Frontier chapters:** `[ESTABLISHED, HYPOTHESIS, CONTESTED]` (e.g., Chapter 83, Evolvability).
- **Architecture documents:** `[ESTABLISHED]` (e.g., this file).

## 10. Validation and Tooling

### 10.1 Schema validation

Automated tools will validate every file's frontmatter against this schema. Validation checks include:

- All required fields are present.
- Field formats match the specifications (e.g., `domain_id` matches `EV-\d{2}-\d{3}`).
- `domain_id` values are unique across the corpus.
- `status` values are from the controlled vocabulary.
- `evidence_labels` values are from the controlled vocabulary.
- `keywords` are lowercase, hyphenated, and from the controlled vocabulary where applicable.

### 10.2 Cross-file consistency

Tools will check consistency across files:

- The `<PART>` component of `domain_id` matches the directory name.
- The `<NNN>` component matches the chapter number for chapter files.
- Cross-references in file bodies resolve to valid `domain_id`s.
- `evidence_labels` in frontmatter are consistent with inline labels in the file body.

### 10.3 Reporting

Validation results are reported in a machine-readable format (e.g., JSON) and a human-readable summary. Errors are categorized by severity:

- **Error:** Missing required field, invalid format, duplicate `domain_id`.
- **Warning:** Inconsistent cross-reference, missing keyword, unusual `evidence_labels` combination.
- **Info:** Suggestions for improvement (e.g., "consider adding keyword X").

## 11. Additional Schema Considerations

### 11.1 Field ordering

The fields in the frontmatter are listed in a specific order for readability:

1. `domain_id` — unique identifier.
2. `title` — human-readable title.
3. `version` — version number.
4. `status` — lifecycle status.
5. `created` — creation date.
6. `last_updated` — last update date.
7. `author_agent` — primary author.
8. `keywords` — search keywords.
9. `evidence_labels` — evidence categories used.

This order is not enforced by tooling but is recommended for consistency. Authors may add additional fields after `evidence_labels` if needed.

### 11.2 Whitespace and formatting

- Use two spaces for indentation (not tabs).
- Use a space after the colon in key-value pairs.
- Use double quotes for strings containing special characters (e.g., colons, commas).
- Lists may be written on a single line or across multiple lines, but consistency within a file is preferred.

**Example:**

```yaml
---
domain_id: EV-09-033
title: Molecular Evolution
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-ch33
keywords: [molecular-evolution, neutral-theory, mutation-rate, molecular-clock, comparative-genomics]
evidence_labels: [ESTABLISHED, CONTESTED]
---
```

### 11.3 Special characters

Field values may contain special characters, but they must be properly escaped:

- Colons (`:`) in strings should be escaped or the string should be quoted.
- Commas (`,`) in lists should be escaped or the list items should be quoted.
- Quotes (`"`) in strings should be escaped as `\"`.

**Example:**

```yaml
title: "Evolutionary Biology: Mechanisms and History"
```

### 11.4 Unicode support

The schema supports Unicode characters (e.g., Greek letters, accented characters). Taxonomic names may include italics (using asterisks or underscores). Mathematical symbols may be included where appropriate.

**Example:**

```yaml
title: "Molecular Evolution — *Homo sapiens* and Beyond"
```

### 11.5 Backward compatibility

The schema is designed to be backward compatible. New fields may be added in future editions without breaking existing files. Unknown fields are ignored by current tooling but preserved in the file. When a field is deprecated, it is marked as such in the schema documentation and a migration path is provided.

## 12. Future Extensions

### 11.1 Additional fields

Future editions may add fields such as:

- `contributors`: List of co-authors.
- `reviewed_by`: List of reviewers.
- `supersedes`: `domain_id` of the file this one replaces.
- `related`: List of related `domain_id`s.
- `license`: License under which the file is published.

These fields will be added to the schema when needed, with backward compatibility maintained (unknown fields are ignored by current tooling).

### 11.2 Structured keywords

Future editions may replace the flat keyword list with a structured keyword object:

```yaml
keywords:
  primary: molecular-evolution
  secondary: [neutral-theory, mutation-rate]
  type: chapter
```

This would enable more precise search and filtering, but adds complexity. The flat list will remain supported for backward compatibility.

### 11.3 Evidence label granularity

Future editions may add optional confidence scores within evidence categories (e.g., `ESTABLISHED-high`, `ESTABLISHED-moderate`). This would provide more granular epistemic information without changing the category system.

## 12. Conclusion

The metadata schema is the contract that makes the corpus machine-readable. By enforcing consistent `domain_id`s, controlled keywords, and explicit evidence labels, it enables automated indexing, cross-referencing, and quality auditing. The schema is deliberately minimal — it captures what is necessary for navigation and verification without burdening authors with excessive metadata.

As the corpus grows, the schema may be extended, but the core fields (`domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `keywords`, `evidence_labels`) are stable and will not change. The schema is versioned independently of the corpus, and changes are documented in a schema changelog (to be created in a future edition).
